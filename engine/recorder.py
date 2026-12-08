"""Recorder: what the player ran during a game, and which of it was risky.

Commands are recorded when they go through `outage shell` (the shell history is read
back when the shell closes) or `outage run`. Commands typed straight into
`docker exec` on the host are not seen.
"""

HISTFILE = "/tmp/.outage_history"
IGNORE = {"exit", "logout"}   # leaving the shell is not an action


def risky_match(cmd, risky):
    """The first risky pattern the command contains, or None."""
    return next((r for r in risky if r in cmd), None)


def record(session, scenario, node, commands):
    """Log commands into the session timeline and flag risky ones. Returns how many were new."""
    n = 0
    for cmd in commands:
        cmd = cmd.strip()
        if not cmd or cmd in IGNORE:
            continue
        n += 1
        session.log("cmd", f"{node}$ {cmd}")
        hit = risky_match(cmd, scenario.risky)
        if hit:
            session.risky.append(f"{node}$ {cmd}")
            session.log("risky", f"{node}$ {cmd} (matches '{hit}')")
    return n


def new_history(runner, container, session, node):
    """History lines written on a node since the last time we looked."""
    r = runner.exec(container, f"cat {HISTFILE} 2>/dev/null", timeout=20)
    lines = [line for line in r.out.splitlines() if line.strip()]
    seen = session.seen.get(node, 0)
    session.seen[node] = len(lines)
    return lines[seen:]
