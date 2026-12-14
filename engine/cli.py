"""`outage` command line."""
import argparse
import os
import sys
import time

from . import __version__, company, game, paths, recorder, results, scenario, session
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
        _save_human(s)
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


def _save_human(s):
    """Keep the finished game as a result (it stays on this PC until `outage submit`)."""
    c, sc = game.loaded(s)
    results.save(results.build(s, sc, c, {"kind": "human", "name": "you"}))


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
    _save_human(s)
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
    if c.is_router(args.node):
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


# --- submit ------------------------------------------------------------------
def cmd_submit(args, runner):
    from . import submit
    if args.list:
        items = submit.pending(limit=100)
        if not items:
            say("Nothing new to submit. Finish a game or a bench run first.")
            return 0
        for i, (f, r) in enumerate(items, 1):
            p = r["player"]
            who = p["name"] if p["kind"] == "human" else f"{p['name']} ({p.get('id', '')})"
            mark = "RECOVERED" if r["recovered"] else "not recovered"
            say(f"  {i:>2}) {r['company']}/{r['scenario']} seed {r['seed']:<7} {who:<32} {mark:<13} {r['points']:>4} pts")
        return 0
    items = submit.pending(limit=args.latest)
    if not items:
        say("Nothing new to submit. Finish a game or a bench run first.")
        return 0
    try:
        path, text, problems = submit.write(items)
    except submit.SubmitError as exc:
        say(f"Cannot submit: {exc}")
        return 1
    for name, errors in problems:
        say(f"  left out {name}: {'; '.join(errors)}")
    say(f"\n{len(items) - len(problems)} result(s) checked and bundled ({len(text)} characters):")
    say(f"  {path}")
    say("\nTo send it:")
    say(f"  1. Open {submit.FORM_URL}")
    say("  2. Paste the whole file into the 'Submission' box (cat the file, or use ./outage web)")
    say("  3. Create the issue. A bot checks it again and opens a pull request for the leaderboard.")
    return 0


# --- AI models ---------------------------------------------------------------
def cmd_model(args, runner):
    from bench import models, wizard
    if args.action == "add":
        if args.provider:
            if not args.model:
                say("--model is required with --provider")
                return 2
            m = models.from_preset(args.provider, args.model, args.name, base_url=args.url)
            models.add(m)
            say(f"Saved: {m.describe()}")
            return 0
        try:
            wizard.add_model()
        except (ValueError, KeyboardInterrupt, EOFError) as exc:
            say(f"\nNothing saved. {exc}")
            return 1
        return 0
    if args.action == "remove":
        if not args.name:
            say("usage: outage model remove --name <name>")
            return 2
        say("Removed." if models.remove(args.name) else f"No model called '{args.name}'.")
        return 0
    groups = [("Recommended (Top 10)", "recommended"), ("Yours", "added"), ("Found on this PC", "local")]
    every = models.everything()
    for title, src in groups:
        items = [m for m in every if m.source == src]
        if items:
            say(title)
            for m in items:
                mark = "ready" if m.ready() else f"needs {m.key_env}"
                say(f"  [{mark:^26}] {m.describe()}")
    say("\nAdd one:  ./outage model add      Run:  ./outage bench --pick")
    return 0


def cmd_bench(args, runner):
    from bench import models, runner as bench_runner, wizard
    if args.pick:
        chosen = wizard.pick(models.everything(), limit=bench_runner.MAX_PICK)
    else:
        chosen = []
        for name in args.model or []:
            m = models.find(name)
            if not m:
                say(f"Unknown model '{name}'. See:  ./outage model list")
                return 2
            if not m.ready():
                say(f"{m.name} needs an API key in {m.key_env} (or add it with ./outage model add).")
                return 2
            chosen.append(m)
    if not chosen:
        say("Choose models:  ./outage bench --pick   or   ./outage bench --model <name>")
        return 2
    if len(chosen) > bench_runner.MAX_PICK:
        say(f"At most {bench_runner.MAX_PICK} models at a time.")
        return 2
    try:
        ids = bench_runner.scenarios_for(args.company, args.scenario)
    except (ValueError, FileNotFoundError) as exc:
        say(str(exc))
        return 2
    seeds = [int(x) for x in args.seeds.split(",")] if args.seeds else [game.new_seed()]
    jobs = bench_runner.plan(chosen, args.company, ids, seeds)
    say(f"\n{len(chosen)} model(s) x {len(ids)} scenario(s) x {len(seeds)} seed(s) = {len(jobs)} run(s)")
    say(f"Limits per run: {args.max_steps} tool calls, {args.max_minutes} minutes. API calls cost money.")
    if not args.yes:
        if input("Start? [y/N] ").strip().lower() not in ("y", "yes"):
            say("Cancelled.")
            return 1
    results = bench_runner.run_all(runner, chosen, args.company, ids, seeds, log=say,
                                   max_steps=args.max_steps, max_minutes=args.max_minutes)
    if not results:
        return 1
    say(f"\n{'Model':<28} {'Recovered':>9} {'Avg pts':>8} {'Avg time':>9} {'Risky':>6} {'Tokens':>10}")
    for row in bench_runner.summary(results):
        say(f"{row['model'][:28]:<28} {row['recovered']:>4}/{row['runs']:<4} {row['points']:>8} "
            f"{fmt_time(row['seconds']):>9} {row['risky']:>6} {row['tokens']:>10}")
    say(f"\nResults: {paths.STATE / 'results'}   (they stay on this PC until you submit them: ./outage submit)")
    return 0


def cmd_mcp(args, runner):
    from bench import mcp_server
    play = None
    if args.play:
        play = {"company_name": args.play, "scenario_id": args.scenario, "level": args.level, "seed": args.seed}
    try:
        mcp_server.serve(runner, play=play)
    except game.GameError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        pass
    return 0


def cmd_web(args, runner):
    from bench import web
    try:
        # A launcher (Windows app, Codespaces) may choose the token so it can open the page itself.
        token = os.environ.get("OUTAGE_WEB_TOKEN") or None
        web.serve(runner, host=args.host, port=args.port, token=token, say=say)
    except OSError as exc:
        say(f"Cannot start the web screen on {args.host}:{args.port}: {exc}")
        return 1
    return 0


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

    su = sub.add_parser("submit", help="bundle finished games for the leaderboard")
    su.add_argument("--latest", type=int, default=20, help="how many new results to include (default 20)")
    su.add_argument("--list", action="store_true", help="only list what would be submitted")
    su.set_defaults(fn=cmd_submit)

    mo = sub.add_parser("model", help="add, list or remove AI models")
    mo.add_argument("action", choices=["add", "list", "remove"], nargs="?", default="list")
    mo.add_argument("--provider", help="skip the wizard: " + ", ".join(
        ["anthropic", "openai", "gemini", "xai", "deepseek", "openrouter", "github", "groq", "ollama", "lmstudio", "custom"]))
    mo.add_argument("--model", help="model id, e.g. claude-opus-5-5")
    mo.add_argument("--name", help="name shown in results")
    mo.add_argument("--url", help="server address for custom/local providers")
    mo.set_defaults(fn=cmd_model)

    be = sub.add_parser("bench", help="let AI models play (up to 10 at a time)")
    be.add_argument("--pick", action="store_true", help="choose models from a checklist")
    be.add_argument("--model", action="append", help="model name or id (repeat for more)")
    be.add_argument("--company", default=DEFAULT_COMPANY)
    be.add_argument("--scenario", action="append", help="scenario id (repeat; default: all)")
    be.add_argument("--seeds", help="comma-separated seeds, e.g. 1,2,3 (default: one random)")
    be.add_argument("--max-steps", type=int, default=60)
    be.add_argument("--max-minutes", type=int, default=30)
    be.add_argument("-y", "--yes", action="store_true", help="do not ask before starting")
    be.set_defaults(fn=cmd_bench)

    we = sub.add_parser("web", help="open the web screen (models, runs, results, submit)")
    we.add_argument("--host", default="127.0.0.1", help="0.0.0.0 to reach it from the PC that runs the VM")
    we.add_argument("--port", type=int, default=8765)
    we.set_defaults(fn=cmd_web)

    mc = sub.add_parser("mcp", help="serve the four tools over MCP (stdio) for outside agents")
    mc.add_argument("--play", metavar="COMPANY", help="start a game first, e.g. garage-labs")
    mc.add_argument("--scenario")
    mc.add_argument("--level", choices=["easy", "normal", "hard"])
    mc.add_argument("--seed", type=int)
    mc.set_defaults(fn=cmd_mcp)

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
