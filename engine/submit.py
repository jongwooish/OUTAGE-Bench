"""Bundle finished games into one submission text for the leaderboard.

Nothing is sent anywhere: you paste the text into the "Result submission" issue form on
GitHub, a bot checks it again and opens a pull request, and the maintainer merges it.
Every result is checked here first, so a broken or leaky result never leaves your PC.
"""
import json
import time

from . import __version__, paths, results, validate

MAX_CHARS = 60000           # an issue body holds 65,536 characters
REPO_URL = "https://github.com/jongwooish/OUTAGE-Bench"
FORM_URL = f"{REPO_URL}/issues/new?template=04-result-submission.yml"


class SubmitError(Exception):
    pass


def sent_file():
    return paths.STATE / "submitted.json"


def already_sent():
    try:
        return set(json.loads(sent_file().read_text()))
    except (OSError, ValueError):
        return set()


def pending(limit=20):
    """Finished local results that were not submitted yet, newest first."""
    done = already_sent()
    return [(f, r) for f, r in results.local() if f.name not in done][:limit]


def bundle(items):
    """items: [(path, result)]. Returns (text, problems). Results with problems are left out."""
    good, problems = [], []
    for f, r in items:
        errors = validate.check_result(r)
        if errors:
            problems.append((f.name, errors))
        else:
            good.append(r)
    if not good:
        raise SubmitError("no result passed the checks")
    data = {"format": results.FORMAT, "outage_version": __version__, "results": good}
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    if len(text) > MAX_CHARS:
        raise SubmitError(f"too large for one issue ({len(text)} characters) - submit fewer results at a time")
    return text, problems


def write(items):
    """Bundle, save to .outage/submissions/, remember what was included. Returns (path, text, problems)."""
    text, problems = bundle(items)
    folder = paths.STATE / "submissions"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"submission-{time.strftime('%Y%m%d-%H%M%S')}.json"
    path.write_text(text + "\n", encoding="utf-8")
    bad = {name for name, _ in problems}
    done = already_sent() | {f.name for f, _ in items if f.name not in bad}
    sent_file().write_text(json.dumps(sorted(done), indent=2) + "\n")
    return path, text, problems
