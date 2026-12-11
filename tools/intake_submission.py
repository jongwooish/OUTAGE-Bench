#!/usr/bin/env python3
"""Turn a "Result submission" issue into result files (run by the submission bot).

    python3 tools/intake_submission.py --body issue.md --user LOGIN --issue 12 --summary out.md

Reads the JSON pasted into the issue, checks every result again, and - only if all pass -
writes them to data/results/community/<user>/ (models and agents) or
data/results/human/<user>/ (people). The issue author's GitHub name is recorded as the
submitter. Exit code 0 = files written, 1 = nothing written (see the summary).
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine import paths, results  # noqa: E402
from engine.validate import check_result, items  # noqa: E402

LOGIN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")


def extract_json(body):
    """The pasted JSON: inside a ```json fence if there is one, else from the first { to the last }."""
    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", body, re.S)
    text = m.group(1) if m else body[body.find("{"): body.rfind("}") + 1]
    if not text:
        raise ValueError("no JSON found - paste the whole submission file into the Submission box")
    return json.loads(text)


def intake(body, user, data_dir=None):
    """Returns (written_paths, summary_lines). Writes nothing unless every result passes."""
    if not LOGIN.match(user or ""):
        return [], [f"Invalid GitHub user name: {user!r}"]
    try:
        data = extract_json(body)
    except ValueError as exc:
        return [], [f"Could not read the submission: {exc}"]
    found = items(data)
    if not found or not all(isinstance(r, dict) for r in found):
        return [], ["The submission holds no results."]
    lines, bad = [], 0
    for i, r in enumerate(found, 1):
        errors = check_result(r)
        tag = f"{r.get('company', '?')}/{r.get('scenario', '?')} seed {r.get('seed', '?')}"
        if errors:
            bad += 1
            lines.append(f"- ❌ #{i} {tag}: " + "; ".join(errors))
        else:
            who = r["player"]["name"] if r["player"]["kind"] != "human" else user
            lines.append(f"- ✅ #{i} {tag} - {who}: {r['points']} pts ({r['rank']})")
    if bad:
        return [], [f"{bad} of {len(found)} result(s) failed the checks, so nothing was added:", ""] + lines
    root = data_dir or (paths.REPO / "data" / "results")
    written = []
    for r in found:
        r = dict(r)
        r["submitted_by"] = user
        if r["player"]["kind"] == "human":
            r["player"] = {**r["player"], "name": user}
        folder = root / ("human" if r["player"]["kind"] == "human" else "community") / user.lower()
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / results.file_name(r)
        if path.exists():
            lines.append(f"- (already on the leaderboard: {path.name})")
            continue
        path.write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        written.append(path)
    if not written:
        return [], ["Every result in this submission is already on the leaderboard."] + lines
    return written, [f"All {len(found)} result(s) passed the checks.", ""] + lines


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--body", required=True)
    ap.add_argument("--user", required=True)
    ap.add_argument("--issue", required=True)
    ap.add_argument("--summary", required=True)
    a = ap.parse_args(argv)
    written, lines = intake(Path(a.body).read_text(encoding="utf-8"), a.user)
    Path(a.summary).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    for p in written:
        print(f"wrote {p.relative_to(paths.REPO)}")
    return 0 if written else 1


if __name__ == "__main__":
    sys.exit(main())
