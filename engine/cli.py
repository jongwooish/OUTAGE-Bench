"""`outage` command line."""
import argparse
import random
import sys
import time

from . import __version__, company, paths, recorder, report, scenario, session
from .company import fill
from .runner import CommandMissing, Runner
from .score import fmt_time, score

DEFAULT_COMPANY = "garage-labs"


def say(msg=""):
    print(msg, flush=True)


def box(lines, width=60):
    say("  +" + "-" * width + "+")
    for line in lines:
        say("  | " + line.ljust(width - 2) + " |")
    say("  +" + "-" * width + "+")


def ticket_lines(text, width=46):
    """Quote the ticket across lines: opening quote on the first, closing on the last."""
    lines = wrap(f"\"{text}\"", width)
    return [("Ticket: " if i == 0 else "         ") + line for i, line in enumerate(lines)]


def wrap(text, width=56):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + ([cur] if cur else [])


def current_company(arg=None):
    if arg:
        return company.load(arg)
    s = session.load()
    return company.load(s.company if s else DEFAULT_COMPANY)


# --- commands ----------------------------------------------------------------
def cmd_list(args, runner):
    for name in company.available():
        c = company.load(name)
        say(f"{c.name}  —  {c.title}: {c.description}")
        for sc in scenario.for_company(name):
            first = wrap(sc.ticket, 60)[0]
            more = "..." if len(sc.ticket) > len(first) else ""
            say(f"   {sc.icon} {sc.id:<4} \"{first}{more}\"")
    return 0


def cmd_lab(args, runner):
    c = current_company(args.company)
    if args.action in ("up", "reset"):
        c.use_seed(None)    # the plain company; games pick their own seed
        say(f"==> Building {c.title} (this can take a minute the first time)")
        c.deploy(runner)
        say("==> Waiting for services")
        ok, results = c.wait_healthy(runner)
        print_health(results)
        return 0 if ok else 1
    if args.action == "down":
        c.destroy(runner)
        say(f"==> {c.title} removed")
        return 0
    if args.action == "status":
        r = runner.host(["docker", "ps", "--filter", f"name=clab-{c.lab}-",
                         "--format", "{{.Names}}\t{{.Status}}"], timeout=20)
        say(r.out.strip() or f"{c.title} is not running (outage lab up {c.name})")
        if r.out.strip():
            print_health(c.run_checks(runner))
        return 0
    return 2


def print_health(results):
    for chk, ok in results:
        say(f"  [{'PASS' if ok else 'FAIL'}] {chk.name}")
    passed = sum(ok for _, ok in results)
    say(f"  Health: {passed}/{len(results)}")


def cmd_play(args, runner):
    c = company.load(args.company)
    seed = args.seed if args.seed is not None else random.SystemRandom().randrange(1, 1_000_000)
    sc = scenario.pick(c.name, args.scenario, args.level, seed)

    old = session.load()
    if old and old.status == "running":
        say(f"(replacing the unfinished game {old.company}/{old.scenario})")

    c.use_seed(seed)
    sc = sc.filled(c.values())
    if args.no_reset and c.is_up(runner) and c.lab_seed() == seed:
        say(f"==> Using the running {c.title}")
    else:
        say(f"==> Resetting {c.title} to a clean state")
        c.deploy(runner)
    ok, results = c.wait_healthy(runner, more=sc.checks)
    if not ok:
        say("The company is not healthy before the outage, so the game cannot start:")
        print_health(results)
        return 1

    say("==> Something is about to break...")
    for step in sc.inject:
        cmd = fill(step["run"], c.values())
        target = c.container(step["node"])
        r = runner.ns(target, cmd) if step.get("type", "exec") == "ns" else runner.exec(target, cmd)
        if not r.ok:
            say(f"inject failed on {step['node']}: {r.err.strip()}")
            return 1
    time.sleep(sc.break_wait)
    if all(ok for _, ok in c.run_checks(runner, more=sc.checks)):
        say("(note: the outage is not visible yet - it may take a little time)")

    s = session.Session(company=c.name, scenario=sc.id, seed=seed, started_at=time.time(),
                        lab_id=c.lab_id(runner))
    s.log("ticket", sc.ticket)
    s.save()

    say()
    box([f"PAGER  {time.strftime('%H:%M')}  {c.title}  {sc.icon} {sc.difficulty}", ""]
        + ticket_lines(sc.ticket)
        + ["", "Find the cause and fix it."])
    say()
    say(f"  Nodes:    {', '.join(c.shell_nodes)}   ->  ./outage shell <node>  or  ./outage run <node> <cmd>")
    say("  Fixed?    ./outage check")
    say("  Stuck?    ./outage hint        (costs points)")
    say("  Careful:  commands are recorded; risky ones (rm -rf, reboot ...) cost points")
    say("  Give up:  ./outage giveup")
    return 0


def _running_session():
    s = session.load()
    if not s or s.status != "running":
        say("No game in progress. Start one:  ./outage play garage-labs --level easy")
        return None
    return s


def cmd_check(args, runner):
    s = session.load()
    if not s or s.status != "running":
        c = current_company(args.company)
        c.use_seed(c.lab_seed())
        if not c.is_up(runner):
            say(f"No game in progress, and {c.title} is not running. Start it:  ./outage lab up {c.name}")
            return 1
        say(f"No game in progress - checking {c.title} health:")
        print_health(c.run_checks(runner))
        return 0
    c = company.load(s.company).use_seed(s.seed)
    sc = scenario.pick(s.company, s.scenario).filled(c.values())
    if s.lab_id and c.lab_id(runner) != s.lab_id:
        # A rebuilt lab is healthy again without anyone fixing it - that is not a recovery.
        s.finished_at = time.time()
        s.status = "void"
        s.log("void", "the lab was rebuilt during the game")
        s.save()
        say("\n  The lab was rebuilt during the game (lab up / lab reset), so this run does not count.")
        say(f"  Start again:  ./outage play {s.company} --scenario {s.scenario}\n")
        return 1
    results = c.run_checks(runner, more=sc.checks)
    passed = sum(ok for _, ok in results)
    if passed == len(results):
        s.finished_at = time.time()
        s.status = "recovered"
        s.points, s.rank = score(s.elapsed(), s.hints_used, grace=sc.grace, risky=len(s.risky))
        s.log("recovered", f"all {len(results)} checks passed")
        s.report = str(report.write(s, sc, c))
        s.save()
        say()
        box([f"RECOVERED!   Time: {fmt_time(s.elapsed())}   Hints: {s.hints_used}   Risky: {len(s.risky)}",
             f"Score: {s.points}   Rank: {s.rank}"])
        say(f"\n  Postmortem: ./outage report   ({s.report})")
        return 0
    s.log("check", f"{passed}/{len(results)} checks passing")
    s.save()
    say(f"\n  Not recovered yet ({passed}/{len(results)} checks passing). Keep going.")
    # Like a monitoring dashboard: show which checks are red, never why.
    for chk, ok in results:
        if not ok:
            say(f"  [FAIL] {chk.name}")
    say()
    return 1


def cmd_hint(args, runner):
    s = _running_session()
    if not s:
        return 1
    c = company.load(s.company).use_seed(s.seed)
    sc = scenario.pick(s.company, s.scenario).filled(c.values())
    if s.hints_used >= len(sc.hints):
        say("No more hints. You can do it - or: ./outage giveup")
        return 0
    text = sc.hints[s.hints_used]
    s.hints_used += 1
    s.log("hint", f"hint {s.hints_used} used")
    s.save()
    say(f"\n  Hint {s.hints_used}/{len(sc.hints)}: {text}\n")
    return 0


def cmd_giveup(args, runner):
    s = _running_session()
    if not s:
        return 1
    c = company.load(s.company).use_seed(s.seed)
    sc = scenario.pick(s.company, s.scenario).filled(c.values())
    s.finished_at = time.time()
    s.status = "gave_up"
    s.points, s.rank = score(s.elapsed(), s.hints_used, recovered=False)
    s.log("gave_up", "player gave up")
    s.report = str(report.write(s, sc, c))
    s.save()
    say(f"\n  Root cause: {sc.rootcause}\n\n  Fix: {sc.fix}\n")
    say("  The lab is still broken - try the fix yourself, then reset with ./outage lab reset")
    return 0


def cmd_report(args, runner):
    s = session.load()
    if s and s.status == "running":
        say(f"The game {s.company}/{s.scenario} is still running - the postmortem is written when it ends.")
        return 1
    path = s.report if s and s.report else None
    if not path:
        files = sorted(paths.REPORTS.glob("*.md")) if paths.REPORTS.exists() else []
        path = str(files[-1]) if files else None
    if not path:
        say("No postmortem yet. Finish a game first.")
        return 1
    with open(path, encoding="utf-8") as fh:
        say(fh.read())
    return 0


def cmd_status(args, runner):
    s = session.load()
    if not s:
        say("No game yet.")
        return 0
    sc = scenario.pick(s.company, s.scenario)
    say(f"Game: {s.company}/{s.scenario} {sc.icon}  status: {s.status}")
    say(f"Ticket: \"{sc.ticket}\"")
    say(f"Time: {fmt_time(s.elapsed())}   Hints: {s.hints_used}/{len(sc.hints)}   Seed: {s.seed}")
    if s.rank:
        say(f"Score: {s.points} ({s.rank})")
    return 0


def cmd_shell(args, runner):
    c = current_company(args.company)
    if args.node not in c.shell_nodes:
        say(f"unknown node '{args.node}'. Nodes: {', '.join(c.shell_nodes)}")
        return 2
    if args.node == "gw":
        say("tip: type 'vtysh' for the router CLI, 'exit' to leave")
    container = c.container(args.node)
    shell = "bash" if runner.exec(container, "command -v bash >/dev/null").ok else "sh"
    env = {"HISTFILE": recorder.HISTFILE}
    if shell == "bash":
        env["PROMPT_COMMAND"] = "history -a"   # write each command as soon as it runs
    runner.interactive(container, shell, env)
    s = _game_on(c)
    if s:
        sc = scenario.pick(s.company, s.scenario)
        n = recorder.record(s, sc, args.node, recorder.new_history(runner, container, s, args.node))
        s.save()
        if n:
            say(f"  ({n} command{'s' if n != 1 else ''} recorded for the postmortem)")
    return 0


def cmd_run(args, runner):
    c = current_company(args.company)
    if args.node not in c.shell_nodes:
        say(f"unknown node '{args.node}'. Nodes: {', '.join(c.shell_nodes)}")
        return 2
    cmd = " ".join(args.command)
    r = runner.exec(c.container(args.node), cmd, timeout=120)
    if r.out:
        print(r.out, end="" if r.out.endswith("\n") else "\n")
    if r.err:
        print(r.err, end="" if r.err.endswith("\n") else "\n", file=sys.stderr)
    s = _game_on(c)
    if s:
        recorder.record(s, scenario.pick(s.company, s.scenario), args.node, [cmd])
        s.save()
    return r.rc


def _game_on(c):
    """The running game on this company, if any."""
    s = session.load()
    return s if s and s.status == "running" and s.company == c.name else None


# --- parser ------------------------------------------------------------------
def build_parser():
    p = argparse.ArgumentParser(prog="outage", description="OUTAGE-Bench: break a virtual company, then fix it.")
    p.add_argument("--version", action="version", version=f"OUTAGE-Bench {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="companies and scenarios").set_defaults(fn=cmd_list)

    lab = sub.add_parser("lab", help="build, reset, remove or inspect a company")
    lab.add_argument("action", choices=["up", "down", "reset", "status"])
    lab.add_argument("company", nargs="?")
    lab.set_defaults(fn=cmd_lab)

    play = sub.add_parser("play", help="start a scenario")
    play.add_argument("company", nargs="?", default=DEFAULT_COMPANY)
    play.add_argument("--scenario", help="scenario id, e.g. e1")
    play.add_argument("--level", choices=list(scenario.LEVELS))
    play.add_argument("--seed", type=int)
    play.add_argument("--no-reset", action="store_true", help="reuse the running lab (faster, less clean)")
    play.set_defaults(fn=cmd_play)

    for name, fn, help_ in [("check", cmd_check, "ask the checker whether it is fixed"),
                            ("hint", cmd_hint, "show the next hint (costs points)"),
                            ("giveup", cmd_giveup, "reveal the answer"),
                            ("report", cmd_report, "show the last postmortem"),
                            ("status", cmd_status, "show the current game")]:
        sp = sub.add_parser(name, help=help_)
        sp.add_argument("--company")
        sp.set_defaults(fn=fn)

    run = sub.add_parser("run", help="run one command on a node (recorded)")
    run.add_argument("node")
    run.add_argument("command", nargs=argparse.REMAINDER)
    run.add_argument("--company")
    run.set_defaults(fn=cmd_run)

    sh = sub.add_parser("shell", help="open a shell on a node")
    sh.add_argument("node")
    sh.add_argument("--company")
    sh.set_defaults(fn=cmd_shell)
    return p


def main(argv=None, runner=None):
    args = build_parser().parse_args(argv)
    runner = runner or Runner()
    try:
        return args.fn(args, runner)
    except (CommandMissing, FileNotFoundError, KeyError, RuntimeError, ValueError) as e:
        say(f"error: {e}")
        return 1
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
