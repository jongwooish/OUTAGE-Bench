#!/usr/bin/env python3
"""Run the official benchmark (used by .github/workflows/official-bench.yml).

    python3 tools/official_run.py --companies all --seed 20261214 --max-minutes 10

1. Picks the models: GitHub Models from bench/official.toml that exist in the live catalog,
   plus roster models whose API key is set in the environment.
2. Lets each model play every scenario of the chosen companies with the same seed.
3. Moves the model results into data/results/official/<model>/ and checks them.
Nothing here needs a key in the repository: keys come from the environment only.
"""
import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys
import tomllib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from bench import models  # noqa: E402
from engine import company, paths, results  # noqa: E402

CATALOG = "https://models.github.ai/catalog/models"


def catalog(token):
    """The live GitHub Models catalog, or [] if it cannot be read (then the list is used as is)."""
    req = urllib.request.Request(CATALOG, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
    except OSError as exc:
        print(f"catalog not reachable: {exc}")
        return []
    try:
        data = json.loads(raw)
    except ValueError:
        print(f"catalog answer is not JSON (first bytes: {raw[:120]!r}) - using bench/official.toml as is")
        return []
    return data if isinstance(data, list) else data.get("models", []) if isinstance(data, dict) else []


def pick_models(wanted):
    chosen = []
    token = os.environ.get("GITHUB_TOKEN", "")
    if token:
        cat = catalog(token)
        ids = {m.get("id", "").lower(): m for m in cat}
        listed = tomllib.loads((ROOT / "bench" / "official.toml").read_text())["github_models"]
        gh = [i for i in listed if i.lower() in ids] if cat else list(listed)
        if not gh and cat:
            gh = [m["id"] for m in cat if "tool-calling" in (m.get("capabilities") or [])][:3]
        for mid in gh:
            name = ids.get(mid.lower(), {}).get("name") or mid
            chosen.append(models.from_preset("github", mid, f"{name} (GitHub Models)"))
    chosen += [m for m in models.recommended() if m.key_env and os.environ.get(m.key_env)]
    if wanted:
        chosen = [m for m in chosen if m.name in wanted or m.model in wanted]
    return chosen


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--companies", default="garage-labs", help="comma-separated, or all")
    ap.add_argument("--models", default="", help="comma-separated names or ids (default: all picked)")
    ap.add_argument("--seed", default="", help="one seed for every run (default: today's date)")
    ap.add_argument("--max-minutes", default="10")
    ap.add_argument("--max-steps", default="40")
    args = ap.parse_args(argv)

    names = company.available() if args.companies.strip() in ("", "all") else [c.strip() for c in args.companies.split(",")]
    seed = args.seed.strip() or datetime.date.today().strftime("%Y%m%d")
    wanted = [m.strip() for m in args.models.split(",") if m.strip()]
    chosen = pick_models(wanted)
    if not chosen:
        print("No model to run: no GITHUB_TOKEN with models access and no API key secrets.")
        return 1
    print("Models:", ", ".join(m.describe() for m in chosen))
    print("Companies:", ", ".join(names), "| seed", seed)

    # The bench command finds models by name in models.json - write them there.
    models.save_added(chosen)
    done = paths.STATE / "results"
    before = set(done.glob("*.json")) if done.exists() else set()
    for c in names:
        for m in chosen:
            print(f"\n=== {m.name} on {c} ===", flush=True)
            subprocess.run([str(ROOT / "outage"), "bench", "--model", m.name, "--company", c, "--seeds", seed,
                            "--max-minutes", args.max_minutes, "--max-steps", args.max_steps, "-y"], cwd=ROOT)
            subprocess.run([str(ROOT / "outage"), "lab", "down", c], cwd=ROOT)

    moved = []
    for f in sorted(set(done.glob("*.json")) - before) if done.exists() else []:
        r = json.loads(f.read_text(encoding="utf-8"))
        if r.get("player", {}).get("kind") != "model":
            continue
        target = ROOT / "data" / "results" / "official" / results.slug(r["player"]["name"])
        target.mkdir(parents=True, exist_ok=True)
        moved.append(shutil.copy2(f, target / f.name))
    print(f"\n{len(moved)} official result(s) written.")
    if moved:
        return subprocess.run([sys.executable, str(ROOT / "tools" / "validate_results.py"), *map(str, moved)]).returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
