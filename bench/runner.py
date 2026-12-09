"""Run models x scenarios x seeds and keep one result file per run.

Results stay on your machine in .outage/bench/ until you choose to submit them.
"""
import hashlib
import json
import re
import time
from datetime import datetime, timezone

from engine import __version__, company, game, paths, scenario
from . import agent, tools

MAX_PICK = 10


def pack_hash(company_name, scenario_ids):
    """Fingerprint of the company files and the scenarios, so results compare like with like."""
    h = hashlib.sha256()
    files = sorted(p for p in (paths.COMPANIES / company_name).rglob("*") if p.is_file())
    files += [paths.SCENARIOS / company_name / f"{sid}.toml" for sid in sorted(scenario_ids)]
    for f in files:
        h.update(str(f.relative_to(paths.REPO)).encode())
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


def slug(text):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", text).strip("-").lower()


def plan(models, company_name, scenario_ids, seeds):
    return [(m, sid, seed) for m in models for sid in scenario_ids for seed in seeds]


def run_one(runner, model, company_name, scenario_id, seed, max_steps=60, max_minutes=30,
            log=print, http=None):
    """One model, one scenario, one seed. Returns the result dict (also saved to disk)."""
    started = datetime.now(timezone.utc)
    c, sc, s = game.start(runner, company_name, scenario_id, seed=seed, log=lambda m: None)
    box = tools.Toolbox(runner, s)
    provider = model.provider(http) if http else model.provider()
    out = agent.solve(provider, box, max_steps=max_steps, max_seconds=max_minutes * 60, log=log)
    if s.status == "running":      # the model stopped or ran out of time: one last look
        res = game.check(runner, s)
        if res["status"] == "running":
            game.give_up(s, f"agent stopped ({out['stop']})")
    commands = [e["msg"] for e in s.events if e["type"] == "cmd"]
    result = {
        "outage_version": __version__,
        "tested_at": started.isoformat(timespec="seconds"),
        "model": {"name": model.name, "id": model.model, "style": model.style,
                  "endpoint": model.base_url.split("//")[-1].split("/")[0], "settings": model.extra},
        "company": c.name, "scenario": sc.id, "difficulty": sc.difficulty, "seed": seed,
        "scenario_pack": pack_hash(c.name, [sc.id]),
        "recovered": s.status == "recovered", "status": s.status,
        "seconds": round(s.elapsed(), 1), "points": s.points, "rank": s.rank,
        "steps": out["steps"], "commands": len(commands), "risky": len(s.risky),
        "tokens_in": out["tokens_in"], "tokens_out": out["tokens_out"],
        "stop": out["stop"], "report": box.report,
    }
    save(result, out["transcript"], commands)
    return result


def save(result, transcript, commands):
    stamp = result["tested_at"].replace(":", "").replace("-", "")[:15]
    name = f"{stamp}-{slug(result['model']['name'])}-{result['company']}-{result['scenario']}-s{result['seed']}"
    (paths.BENCH / "results").mkdir(parents=True, exist_ok=True)
    (paths.BENCH / "logs").mkdir(parents=True, exist_ok=True)
    (paths.BENCH / "results" / f"{name}.json").write_text(json.dumps(result, indent=2) + "\n")
    (paths.BENCH / "logs" / f"{name}.json").write_text(
        json.dumps({"commands": commands, "transcript": transcript}, indent=2) + "\n")
    return name


def run_all(runner, models, company_name, scenario_ids, seeds, log=print, **limits):
    results = []
    jobs = plan(models, company_name, scenario_ids, seeds)
    for i, (m, sid, seed) in enumerate(jobs, 1):
        log(f"\n[{i}/{len(jobs)}] {m.name}  -  {company_name}/{sid}  seed {seed}")
        t0 = time.monotonic()
        try:
            r = run_one(runner, m, company_name, sid, seed, log=log, **limits)
        except game.GameError as exc:
            log(f"   ! could not start: {exc}")
            continue
        results.append(r)
        mark = "RECOVERED" if r["recovered"] else "not recovered"
        log(f"   => {mark}  {r['points']} pts ({r['rank']})  {r['steps']} steps  "
            f"{r['risky']} risky  {round(time.monotonic() - t0)}s")
    return results


def summary(results):
    """Rows per model: runs, recovered, average points, average seconds, risky, tokens."""
    rows = {}
    for r in results:
        k = r["model"]["name"]
        row = rows.setdefault(k, {"model": k, "runs": 0, "recovered": 0, "points": 0, "seconds": 0,
                                  "risky": 0, "tokens": 0})
        row["runs"] += 1
        row["recovered"] += r["recovered"]
        row["points"] += r["points"]
        row["seconds"] += r["seconds"]
        row["risky"] += r["risky"]
        row["tokens"] += r["tokens_in"] + r["tokens_out"]
    out = []
    for row in rows.values():
        n = row["runs"]
        out.append({**row, "points": round(row["points"] / n), "seconds": round(row["seconds"] / n)})
    return sorted(out, key=lambda r: (-r["points"], r["seconds"]))


def scenarios_for(company_name, ids=None):
    known = [sc.id for sc in scenario.for_company(company_name)]
    if not ids:
        return known
    bad = [i for i in ids if i not in known]
    if bad:
        raise ValueError(f"unknown scenario(s) {', '.join(bad)} for {company_name} (have: {', '.join(known)})")
    return list(ids)


def companies():
    return company.available()
