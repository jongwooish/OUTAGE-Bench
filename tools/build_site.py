#!/usr/bin/env python3
"""Build the leaderboard site: site/ (pages) + data.json (every result in data/results/).

    python3 tools/build_site.py            # writes _site/, open _site/index.html via a web server
    python3 -m http.server -d _site 8000   # then http://localhost:8000

Badges come from where a result lives: data/results/official/ -> ✅, community/ -> 🟡
(🔁 once "reproduced": true is set after an official re-run), human/ -> the human league.
"""
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine import paths, recorder, scenario  # noqa: E402
from engine.submit import REPO_URL  # noqa: E402

# The scenario designer knows every answer, so their own games are shown as a reference
# record next to the human league, never ranked in it.
DESIGNERS = {"jongwooish"}

KEEP = ["player", "company", "scenario", "difficulty", "seed", "scenario_pack", "status", "recovered",
        "seconds", "hints", "risky", "points", "rank", "commands", "outage_version", "tested_at",
        "submitted_by", "steps", "tokens_in", "tokens_out", "stop"]


def badge(rel, r):
    top = rel.parts[0]
    if top == "official":
        return "official"
    if top == "human":
        return "reference" if str(r.get("submitted_by", "")).lower() in DESIGNERS else "human"
    return "reproduced" if r.get("reproduced") else "community"


def risky_lines(r):
    try:
        risky = scenario.pick(r["company"], r["scenario"]).risky
    except (FileNotFoundError, ValueError, KeyError):
        return []
    out = []
    for line in r.get("commands", []):
        cmd = line.split("$ ", 1)[1] if "$ " in line else line
        if recorder.risky_match(cmd, risky):
            out.append(line)
    return out


def collect(root):
    items = []
    for f in sorted(root.rglob("*.json")):
        try:
            r = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            print(f"skip {f}: not JSON", file=sys.stderr)
            continue
        rel = f.relative_to(root)
        item = {k: r[k] for k in KEEP if k in r}
        item["player"] = {k: v for k, v in r.get("player", {}).items() if k in ("kind", "name", "id", "style")}
        item["id"] = rel.with_suffix("").as_posix()
        item["badge"] = badge(rel, r)
        item["risky_commands"] = risky_lines(r)
        items.append(item)
    return items


def build(out=None, data_root=None):
    out = Path(out or paths.REPO / "_site")
    root = Path(data_root or paths.REPO / "data" / "results")
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(paths.REPO / "site", out)
    data = {"generated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "repo": REPO_URL,
            "results": collect(root)}
    (out / "data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    (out / ".nojekyll").write_text("")
    return out, len(data["results"])


if __name__ == "__main__":
    folder, n = build()
    print(f"built {folder.name}/ with {n} result(s)")
