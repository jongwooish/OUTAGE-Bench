"""One game, without the terminal: start, run a command, check, hint, give up.

The CLI (people), the bench agent (AI models) and the MCP server (outside agents)
all play through these functions, so every player gets the same rules, the same
recorder and the same score.
"""
import random
import time

from . import company, recorder, report, scenario, session
from .company import fill
from .score import score


class GameError(Exception):
    """The game could not start or continue (message is for the player)."""


def new_seed():
    return random.SystemRandom().randrange(1, 1_000_000)


def start(runner, company_name, scenario_id=None, level=None, seed=None, no_reset=False,
          log=lambda msg: None):
    """Reset the company, break it, and open a game. Returns (company, scenario, session)."""
    c = company.load(company_name)
    seed = seed if seed is not None else new_seed()
    sc = scenario.pick(c.name, scenario_id, level, seed)
    c.use_seed(seed)
    sc = sc.filled(c.values())
    if no_reset and c.is_up(runner) and c.lab_seed() == seed:
        log(f"==> Using the running {c.title}")
    else:
        log(f"==> Resetting {c.title} to a clean state")
        c.deploy(runner)
    ok, results = c.wait_healthy(runner, more=sc.checks)
    if not ok:
        bad = ", ".join(chk.name for chk, good in results if not good)
        raise GameError(f"The company is not healthy before the outage ({bad}), so the game cannot start.")

    log("==> Something is about to break...")
    for step in sc.inject:
        cmd = fill(step["run"], c.values())
        target = c.container(step["node"])
        r = runner.ns(target, cmd) if step.get("type", "exec") == "ns" else runner.exec(target, cmd)
        if not r.ok:
            raise GameError(f"inject failed on {step['node']}: {r.err.strip()}")
    time.sleep(sc.break_wait)
    if all(ok for _, ok in c.run_checks(runner, more=sc.checks)):
        log("(note: the outage is not visible yet - it may take a little time)")

    s = session.Session(company=c.name, scenario=sc.id, seed=seed, started_at=time.time(),
                        lab_id=c.lab_id(runner))
    s.log("ticket", sc.ticket)
    s.save()
    return c, sc, s


def loaded(s):
    """The company and scenario of a session, with that game's addresses filled in."""
    c = company.load(s.company).use_seed(s.seed)
    return c, scenario.pick(s.company, s.scenario).filled(c.values())


def running():
    s = session.load()
    return s if s and s.status == "running" else None


def check(runner, s):
    """Run every check. Ends the game when all pass (or when the lab was rebuilt).

    Returns a dict: status (running | recovered | void), passed, total, failing (names).
    """
    c, sc = loaded(s)
    if s.lab_id and c.lab_id(runner) != s.lab_id:
        # A rebuilt lab is healthy again without anyone fixing it - that is not a recovery.
        s.finished_at = time.time()
        s.status = "void"
        s.log("void", "the lab was rebuilt during the game")
        s.save()
        return {"status": "void", "passed": 0, "total": 0, "failing": []}
    results = c.run_checks(runner, more=sc.checks)
    passed = sum(ok for _, ok in results)
    failing = [chk.name for chk, ok in results if not ok]
    if not failing:
        s.finished_at = time.time()
        s.status = "recovered"
        s.points, s.rank = score(s.elapsed(), s.hints_used, grace=sc.grace, risky=len(s.risky))
        s.log("recovered", f"all {len(results)} checks passed")
        s.report = str(report.write(s, sc, c))
        s.save()
        return {"status": "recovered", "passed": passed, "total": len(results), "failing": []}
    s.log("check", f"{passed}/{len(results)} checks passing")
    s.save()
    return {"status": "running", "passed": passed, "total": len(results), "failing": failing}


def run(runner, s, node, command, timeout=120):
    """Run one command on a node of the game's company and record it. Returns the Result."""
    c, sc = loaded(s)
    if node not in c.shell_nodes:
        raise GameError(f"unknown node '{node}'. Nodes: {', '.join(c.shell_nodes)}")
    r = runner.exec(c.container(node), command, timeout=timeout)
    recorder.record(s, sc, node, [command])
    s.save()
    return r


def hint(s):
    """The next hint (and count it), or None when there are no more."""
    _, sc = loaded(s)
    if s.hints_used >= len(sc.hints):
        return None
    text = sc.hints[s.hints_used]
    s.hints_used += 1
    s.log("hint", f"hint {s.hints_used} used")
    s.save()
    return text


def give_up(s, reason="player gave up"):
    """End the game as not recovered. Returns the scenario (for its root cause and fix)."""
    c, sc = loaded(s)
    s.finished_at = time.time()
    s.status = "gave_up"
    s.points, s.rank = score(s.elapsed(), s.hints_used, recovered=False)
    s.log("gave_up", reason)
    s.report = str(report.write(s, sc, c))
    s.save()
    return sc
