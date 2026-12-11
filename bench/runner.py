"""Run models x scenarios x seeds and keep one result file per run.

Results stay on your machine in .outage/results/ (transcripts in .outage/bench/logs/)
until you choose to submit them.
"""
import json
import time

from engine import company, game, paths, results, scenario
from . import agent, tools

MAX_PICK = 10


pack_hash = results.pack_hash     # kept here for older imports
slug = results.slug


def plan(models, company_name, scenario_ids, seeds):
    return [(m, sid, seed) for m in models for sid in scenario_ids for seed in seeds]


def run_one(runner, model, company_name, scenario_id, seed, max_steps=60, max_minutes=30,
            log=print, http=None):
    """One model, one scenario, one seed. Returns the result dict (also saved to disk)."""
    c, sc, s = game.start(runner, company_name, scenario_id, seed=seed, log=lambda m: None)
    box = tools.Toolbox(runner, s)
    provider = model.provider(http) if http else model.provider()
    out = agent.solve(provider, box, max_steps=max_steps, max_seconds=max_minutes * 60, log=log)
    if s.status == "running":      # the model stopped or ran out of time: one last look
        res = game.check(runner, s)
        if res["status"] == "running":
            game.give_up(s, f"agent stopped ({out['stop']})")
    player = {"kind": "model", "name": model.name, "id": model.model, "style": model.style,
              "endpoint": model.base_url.split("//")[-1].split("/")[0], "settings": model.extra}
    result = results.build(s, sc, c, player, steps=out["steps"], tokens_in=out["tokens_in"],
                           tokens_out=out["tokens_out"], stop=out["stop"], report=box.report)
    path = results.save(result)
    logs = paths.BENCH / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    (logs / path.name).write_text(json.dumps({"transcript": out["transcript"]}, indent=2) + "\n")
    return result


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
        k = r["player"]["name"]
        row = rows.setdefault(k, {"model": k, "runs": 0, "recovered": 0, "points": 0, "seconds": 0,
                                  "risky": 0, "tokens": 0})
        row["runs"] += 1
        row["recovered"] += r["recovered"]
        row["points"] += r["points"]
        row["seconds"] += r["seconds"]
        row["risky"] += r["risky"]
        row["tokens"] += r.get("tokens_in", 0) + r.get("tokens_out", 0)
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
