#!/usr/bin/env python3
"""Check result files before they reach the leaderboard.

    python3 tools/validate_results.py data/results/**/*.json
    python3 tools/validate_results.py submission.json     # a bundle from `outage submit`

A result passes only if it could have come from a real game with the current rules:
the scenario pack matches, the score is recomputed from the result's own numbers, the
risky count is recomputed from the recorded commands, and nothing private is inside.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.validate import check_result, items  # noqa: E402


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
