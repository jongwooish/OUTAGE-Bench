"""The four tools an AI player gets. Nothing else: no host shell, no internet.

    read_ticket     the ticket, the company and its nodes
    read_alerts     which health checks are red (this is also how a recovery is noticed)
    run_command     run one shell command on one node of the company (recorded)
    submit_report   say what the cause was and what you changed; ends the game

The bench agent and the MCP server both use this module, so a model behind an API
and an agent connected over MCP play by exactly the same rules.
"""
from engine import game

MAX_OUTPUT = 4000          # characters of command output returned to the model
COMMAND_TIMEOUT = 60       # seconds per command

SPECS = [
    {
        "name": "read_ticket",
        "description": "Read the ticket from the user, the company name and the nodes you can run commands on.",
        "parameters": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "read_alerts",
        "description": ("Run the company's health checks and list the ones that fail. When nothing fails, "
                        "the outage is recovered and the clock stops."),
        "parameters": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "run_command",
        "description": ("Run one shell command as root on one node of the company and get its output. "
                        "Nodes are the company's containers; read_ticket lists them and what each one is. "
                        "Routers run FRR (use vtysh). The real internet is not reachable. Commands are recorded; destructive ones "
                        "(rm -rf, reboot, flushing every route ...) cost points."),
        "parameters": {
            "type": "object",
            "properties": {
                "node": {"type": "string", "description": "node name from read_ticket"},
                "command": {"type": "string", "description": "shell command, e.g. nginx -t"},
            },
            "required": ["node", "command"],
        },
    },
    {
        "name": "submit_report",
        "description": ("Finish the game: explain the root cause and what you changed. Call it when "
                        "read_alerts shows no failing checks, or when you cannot fix it."),
        "parameters": {
            "type": "object",
            "properties": {
                "rootcause": {"type": "string", "description": "what was broken and why"},
                "fix": {"type": "string", "description": "what you changed"},
            },
            "required": ["rootcause", "fix"],
        },
    },
]

NAMES = [s["name"] for s in SPECS]


def clip(text, limit=MAX_OUTPUT):
    text = text or ""
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n... ({len(text) - limit} more characters cut)"


class Toolbox:
    """Runs tool calls against the running game. `done` turns True after submit_report."""

    def __init__(self, runner, session):
        self.runner = runner
        self.s = session
        self.done = False
        self.recovered = False
        self.report = None
        self.calls = 0

    def call(self, name, args):
        self.calls += 1
        args = args or {}
        try:
            if name == "read_ticket":
                return self.read_ticket()
            if name == "read_alerts":
                return self.read_alerts()
            if name == "run_command":
                return self.run_command(str(args.get("node", "")), str(args.get("command", "")))
            if name == "submit_report":
                return self.submit_report(str(args.get("rootcause", "")), str(args.get("fix", "")))
            return f"error: unknown tool '{name}'. Tools: {', '.join(NAMES)}"
        except game.GameError as exc:
            return f"error: {exc}"

    def read_ticket(self):
        c, sc = game.loaded(self.s)
        return (f"Company: {c.title} - {c.description}\n"
                f"Nodes: {c.describe_nodes()}\n"
                f"Ticket from the user: \"{sc.ticket}\"")

    def read_alerts(self):
        if self.s.status == "recovered":
            self.recovered = True
            return "No failing checks. The outage is recovered - call submit_report."
        if self.s.status != "running":
            return f"The game is over ({self.s.status})."
        res = game.check(self.runner, self.s)
        if res["status"] == "recovered":
            self.recovered = True
            return (f"All {res['total']} checks pass. The outage is recovered and the clock stopped. "
                    "Call submit_report with the root cause and your fix.")
        if res["status"] == "void":
            self.done = True
            return "The lab was rebuilt during the game. This run does not count."
        failing = "\n".join(f"- {n}" for n in res["failing"])
        return f"{res['passed']}/{res['total']} checks pass. Failing:\n{failing}"

    def run_command(self, node, command):
        if not command.strip():
            return "error: empty command"
        if self.s.status not in ("running", "recovered"):
            return f"The game is over ({self.s.status})."
        r = game.run(self.runner, self.s, node, command, timeout=COMMAND_TIMEOUT)
        out = clip(r.out)
        err = clip(r.err, 1500)
        parts = [f"exit code: {r.rc}"]
        if out:
            parts.append(f"stdout:\n{out}")
        if err:
            parts.append(f"stderr:\n{err}")
        return "\n".join(parts)

    def submit_report(self, rootcause, fix):
        self.report = {"rootcause": rootcause, "fix": fix}
        self.s.log("report", f"cause: {rootcause} | fix: {fix}")
        if self.s.status == "running":
            res = game.check(self.runner, self.s)
            if res["status"] == "recovered":
                self.recovered = True
            elif res["status"] == "running":
                game.give_up(self.s, "submitted a report without recovering")
        self.s.save()
        self.done = True
        return "Report received. The game is over." + (" Recovered." if self.recovered else " Not recovered.")
