#!/usr/bin/env python3
"""Check result files before they reach the leaderboard.

    python3 tools/validate_results.py data/results/**/*.json
    python3 tools/validate_results.py submission.json     # a bundle from `outage submit`

A result passes only if it could have come from a real game with the current rules:
the scenario pack matches, the score is recomputed from the result's own numbers, the
risky count is recomputed from the recorded commands, and nothing private is inside.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine import company, results, scenario  # noqa: E402

REQUIRED = {"format": int, "outage_version": str, "tested_at": str, "player": dict, "company": str,
            "scenario": str, "difficulty": str, "seed": int, "scenario_pack": str, "status": str,
            "recovered": bool, "seconds": int, "grace": int, "hints": int, "risky": int,
            "points": int, "rank": str, "commands": list}
PRIVATE = [
    (r"sk-[A-Za-z0-9_-]{16,}", "an API key (sk-...)"),
    (r"sk-ant-[A-Za-z0-9_-]{10,}", "an Anthropic key"),
    (r"AIza[0-9A-Za-z_-]{30,}", "a Google API key"),
    (r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}", "a GitHub token"),
    (r"gsk_[A-Za-z0-9]{20,}|xai-[A-Za-z0-9]{20,}", "an API key"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "a private key"),
    (r"/home/[A-Za-z0-9._-]+/|/Users/[A-Za-z0-9._-]+/|[A-Za-z]:\\\\Users\\\\", "a personal folder path"),
]
IPV4 = re.compile(r"\b(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})\b")


def private_ip(a, b):
    return a == 10 or a == 127 or (a == 172 and 16 <= b <= 31) or (a == 192 and b == 168) or a == 0


def scan_private(text, ips=True):
    found = [f"contains {what}" for pat, what in PRIVATE if re.search(pat, text)]
    if not ips:
        return found
    for m in IPV4.finditer(text):
        nums = [int(x) for x in m.groups()]
        if all(n <= 255 for n in nums) and not private_ip(nums[0], nums[1]):
            found.append(f"contains a public IP address ({m.group(0)})")
            break
    return found


def check_result(r):
    errors = []
    for key, typ in REQUIRED.items():
        if key not in r:
            errors.append(f"missing '{key}'")
        elif not isinstance(r[key], typ) or (typ is int and isinstance(r[key], bool)):
            errors.append(f"'{key}' should be {typ.__name__}")
    if errors:
        return errors
    if r["format"] != results.FORMAT:
        errors.append(f"unknown format {r['format']}")
    p = r["player"]
    if p.get("kind") not in results.KINDS:
        errors.append(f"player.kind must be one of {', '.join(results.KINDS)}")
    if not str(p.get("name", "")).strip():
        errors.append("player.name is empty")
    if p.get("kind") in ("model", "agent") and not p.get("id"):
        errors.append("a model result needs player.id (the exact model ID)")
    try:
        c = company.load(r["company"])
        sc = scenario.pick(c.name, r["scenario"])
    except (FileNotFoundError, ValueError, KeyError):
        return errors + [f"unknown scenario {r['company']}/{r['scenario']}"]
    if r["scenario_pack"] != results.pack_hash(c.name, [sc.id]):
        errors.append("made with a different scenario pack (update OUTAGE-Bench, play again, then submit)")
    if r["difficulty"] != sc.difficulty:
        errors.append("difficulty does not match the scenario")
    if r["grace"] != sc.grace:
        errors.append("grace does not match the scenario")
    if r["status"] not in ("recovered", "gave_up"):
        errors.append(f"status '{r['status']}' cannot be submitted")
    if r["recovered"] != (r["status"] == "recovered"):
        errors.append("recovered and status disagree")
    if not 0 <= r["seconds"] <= 24 * 3600:
        errors.append("seconds out of range")
    if r["hints"] < 0 or r["hints"] > len(sc.hints):
        errors.append("hints out of range")
    if any(not isinstance(cmd, str) for cmd in r["commands"]):
        errors.append("commands must be strings")
    else:
        risky = results.count_risky(r["commands"], sc.risky)
        if risky != r["risky"]:
            errors.append(f"risky is {r['risky']} but the recorded commands contain {risky}")
    if (r["points"], r["rank"]) != results.rescore(r):
        pts, rank = results.rescore(r)
        errors.append(f"score is {r['points']} ({r['rank']}) but the rules give {pts} ({rank})")
    # Keys and personal paths are searched everywhere. Public IPs only where a player's
    # own setup is described: commands may legitimately mention 8.8.8.8.
    errors += scan_private(json.dumps(r, ensure_ascii=False), ips=False)
    errors += scan_private(json.dumps(r["player"], ensure_ascii=False))
    return errors


def items(data):
    """A file holds one result, or a bundle {"results": [...]} from `outage submit`."""
    if isinstance(data, dict) and "results" in data and isinstance(data["results"], list):
        return data["results"]
    return [data]


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    failed = total = 0
    for name in argv:
        path = Path(name)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"[FAIL] {name}: {exc}")
            failed += 1
            continue
        for i, r in enumerate(items(data), 1):
            total += 1
            label = f"{name}" + (f" #{i}" if len(items(data)) > 1 else "")
            errors = check_result(r) if isinstance(r, dict) else ["not a JSON object"]
            print(f"[{'FAIL' if errors else 'ok  '}] {label}")
            for e in errors:
                print(f"        {e}")
            failed += bool(errors)
    print(f"{total} result(s), {failed} with errors")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
