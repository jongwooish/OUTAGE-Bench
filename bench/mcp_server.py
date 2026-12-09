"""MCP server: the same four tools for agents that speak the Model Context Protocol.

    ./outage play garage-labs --level hard     # start a game (or use --play below)
    ./outage mcp                               # then connect your agent to this command

Messages are JSON-RPC 2.0, one per line on stdin/stdout. Everything for people goes to
stderr, because stdout belongs to the protocol.
"""
import contextlib
import json
import os
import sys

from engine import __version__, game, session
from . import tools

SERVER = {"name": "outage-bench", "version": __version__}
DEFAULT_PROTOCOL = "2025-06-18"


def tool_list():
    return [{"name": t["name"], "description": t["description"], "inputSchema": t["parameters"]}
            for t in tools.SPECS]


class Server:
    def __init__(self, runner):
        self.runner = runner

    def handle(self, msg):
        """One JSON-RPC message in, one response dict out (None for notifications)."""
        method, mid = msg.get("method"), msg.get("id")
        if mid is None:                     # notification (e.g. notifications/initialized)
            return None
        params = msg.get("params") or {}
        try:
            if method == "initialize":
                result = {"protocolVersion": params.get("protocolVersion") or DEFAULT_PROTOCOL,
                          "capabilities": {"tools": {}}, "serverInfo": SERVER,
                          "instructions": "Call read_ticket first. Fix the outage, then submit_report."}
            elif method == "ping":
                result = {}
            elif method == "tools/list":
                result = {"tools": tool_list()}
            elif method == "tools/call":
                result = self.call(params.get("name"), params.get("arguments") or {})
            else:
                return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"unknown method {method}"}}
        except Exception as exc:            # never let one bad call kill the server
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32603, "message": str(exc)}}
        return {"jsonrpc": "2.0", "id": mid, "result": result}

    def call(self, name, args):
        s = game.running() or session.load()
        if not s:
            text, err = "No game. Ask the person to start one: ./outage play garage-labs --level hard", True
        else:
            text = tools.Toolbox(self.runner, s).call(name, args)
            err = text.startswith("error:")
        return {"content": [{"type": "text", "text": text}], "isError": err}


@contextlib.contextmanager
def stdout_to_stderr():
    """Child programs (containerlab) print to stdout; keep that off the protocol stream."""
    sys.stdout.flush()
    saved = os.dup(1)
    os.dup2(2, 1)
    try:
        yield
    finally:
        sys.stdout.flush()
        os.dup2(saved, 1)
        os.close(saved)


def serve(runner, inp=sys.stdin, out=sys.stdout, play=None):
    if play:
        with stdout_to_stderr():
            c, sc, s = game.start(runner, **play, log=lambda m: print(m, file=sys.stderr))
        print(f"Game started: {c.name}/{sc.id} (seed {s.seed}). Waiting for an agent on stdin.", file=sys.stderr)
    server = Server(runner)
    for line in inp:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}}
        else:
            reply = server.handle(msg)
        if reply is not None:
            out.write(json.dumps(reply) + "\n")
            out.flush()
