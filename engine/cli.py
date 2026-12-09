"""`outage` command line."""
import argparse
import sys
import time

from . import __version__, company, game, paths, recorder, scenario, session
from .runner import CommandMissing, Runner
from .score import fmt_time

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
    old = session.load()
    if old and old.status == "running":
        say(f"(replacing the unfinished game {old.company}/{old.scenario})")
    try:
        c, sc, s = game.start(runner, args.company, args.scenario, args.level, args.seed,
                              args.no_reset, log=say)
    except game.GameError as exc:
        say(str(exc))
        return 1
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
    s = game.running()
    if not s:
        say("No game in progress. Start one:  ./outage play garage-labs --level easy")
    return s


def cmd_check(args, runner):
    s = game.running()
    if not s:
        c = current_company(args.company)
        c.use_seed(c.lab_seed())
        if not c.is_up(runner):
            say(f"No game in progress, and {c.title} is not running. Start it:  ./outage lab up {c.name}")
            return 1
        say(f"No game in progress - checking {c.title} health:")
        print_health(c.run_checks(runner))
        return 0
    res = game.check(runner, s)
    if res["status"] == "void":
        say("\n  The lab was rebuilt during the game (lab up / lab reset), so this run does not count.")
        say(f"  Start again:  ./outage play {s.company} --scenario {s.scenario}\n")
        return 1
    if res["status"] == "recovered":
        say()
        box([f"RECOVERED!   Time: {fmt_time(s.elapsed())}   Hints: {s.hints_used}   Risky: {len(s.risky)}",
             f"Score: {s.points}   Rank: {s.rank}"])
        say(f"\n  Postmortem: ./outage report   ({s.report})")
        return 0
    say(f"\n  Not recovered yet ({res['passed']}/{res['total']} checks passing). Keep going.")
    # Like a monitoring dashboard: show which checks are red, never why.
    for name in res["failing"]:
        say(f"  [FAIL] {name}")
    say()
    return 1


def cmd_hint(args, runner):
    s = _running_session()
    if not s:
        return 1
    text = game.hint(s)
    if text is None:
        say("No more hints. You can do it - or: ./outage giveup")
        return 0
    _, sc = game.loaded(s)
    say(f"\n  Hint {s.hints_used}/{len(sc.hints)}: {text}\n")
    return 0


def cmd_giveup(args, runner):
    s = _running_session()
    if not s:
        return 1
    sc = game.give_up(s)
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
    s = _game_on(c)
    r = game.run(runner, s, args.node, cmd) if s else runner.exec(c.container(args.node), cmd, timeout=120)
    if r.out:
        print(r.out, end="" if r.out.endswith("\n") else "\n")
    if r.err:
        print(r.err, end="" if r.err.endswith("\n") else "\n", file=sys.stderr)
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
