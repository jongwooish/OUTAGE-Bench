"""Postmortem writer."""
import time

from . import paths
from .score import fmt_time


def _ts(t):
    return time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime(t))


def write(session, scenario, company):
    paths.ensure_state_dirs()
    stamp = time.strftime("%Y%m%d-%H%M%S", time.gmtime(session.started_at))
    path = paths.REPORTS / f"{stamp}-{company.name}-{scenario.id}.md"
    outcome = {"recovered": "✅ Recovered", "gave_up": "🏳️ Gave up"}.get(session.status, session.status)

    lines = [
        f"# Postmortem — {company.title} / {scenario.id}",
        "",
        "| | |",
        "|---|---|",
        f"| Outcome | {outcome} |",
        f"| Ticket | {scenario.ticket} |",
        f"| Difficulty | {scenario.icon} {scenario.difficulty} |",
        f"| Started | {_ts(session.started_at)} |",
        f"| Time to recover | {fmt_time(session.elapsed())} |",
        f"| Hints used | {session.hints_used} |",
        f"| Risky actions | {len(session.risky)} |",
        f"| Score | {session.points} ({session.rank}) |",
        f"| Seed | {session.seed} |",
        "",
        "## Timeline",
        "",
    ]
    for e in session.events:
        lines.append(f"- `+{fmt_time(e['t'] - session.started_at)}` **{e['type']}** — {e['msg']}")
    lines += [
        "",
        "## Root cause",
        "",
        scenario.rootcause or "_not documented_",
        "",
        "## Fix",
        "",
        scenario.fix or "_not documented_",
        "",
        "## Prevention",
        "",
        scenario.prevention or "_not documented_",
        "",
        "_Commands are recorded when they run through `outage shell` or `outage run`._",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
