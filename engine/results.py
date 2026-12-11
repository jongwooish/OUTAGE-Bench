"""One result format for every player - a person, a model behind an API, an MCP agent.

A result is one game: who played, which scenario pack and seed, what they ran, and the
score. Results are plain JSON so the leaderboard needs no database: the repository's
data/results/ folder is the public database, and every file there was checked by
tools/validate_results.py.
"""
import hashlib
import json
import re
from datetime import datetime, timezone

from . import __version__, company, paths, recorder
from .score import score

FORMAT = 1
KINDS = ("human", "model", "agent")


def pack_hash(company_name, scenario_ids):
    """Fingerprint of the company files and the scenarios, so results compare like with like."""
    h = hashlib.sha256()
    files = sorted(p for p in (paths.COMPANIES / company_name).rglob("*")
                   if p.is_file() and p.name != company.ROLES_FILE)
    files += [paths.SCENARIOS / company_name / f"{sid}.toml" for sid in sorted(scenario_ids)]
    for f in files:
        h.update(str(f.relative_to(paths.REPO)).encode())
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


def slug(text):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", str(text)).strip("-").lower() or "x"


def build(s, sc, c, player, **extra):
    """The result of a finished session. `player` is a dict with at least kind and name."""
    seconds = int(s.elapsed())
    commands = [e["msg"] for e in s.events if e["type"] == "cmd"]
    return {
        "format": FORMAT,
        "outage_version": __version__,
        "tested_at": datetime.fromtimestamp(s.started_at, timezone.utc).isoformat(timespec="seconds"),
        "player": player,
        "company": c.name,
        "scenario": sc.id,
        "difficulty": sc.difficulty,
        "seed": s.seed,
        "scenario_pack": pack_hash(c.name, [sc.id]),
        "status": s.status,
        "recovered": s.status == "recovered",
        "seconds": seconds,
        "grace": sc.grace,
        "hints": s.hints_used,
        "risky": len(s.risky),
        "points": s.points if s.points is not None else 0,
        "rank": s.rank or "F",
        "commands": commands,
        **extra,
    }


def rescore(r):
    """Points and rank as the rules say, from the result's own numbers."""
    return score(r["seconds"], r["hints"], r["recovered"], grace=r["grace"], risky=r["risky"])


def count_risky(commands, risky_actions):
    """How many recorded commands ("node$ cmd") contain a risky pattern."""
    n = 0
    for line in commands:
        cmd = line.split("$ ", 1)[1] if "$ " in line else line
        n += recorder.risky_match(cmd, risky_actions) is not None
    return n


def file_name(r):
    stamp = r["tested_at"].replace(":", "").replace("-", "")[:15]
    return f"{stamp}-{slug(r['player']['name'])}-{r['company']}-{r['scenario']}-s{r['seed']}.json"


def save(r, folder=None):
    folder = folder or (paths.STATE / "results")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / file_name(r)
    path.write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def local():
    """Results on this machine, newest first."""
    folder = paths.STATE / "results"
    if not folder.exists():
        return []
    out = []
    for f in sorted(folder.glob("*.json"), reverse=True):
        try:
            out.append((f, json.loads(f.read_text(encoding="utf-8"))))
        except ValueError:
            continue
    return out
