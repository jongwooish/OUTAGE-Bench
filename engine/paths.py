"""Where things live."""
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
COMPANIES = REPO / "companies"
SCENARIOS = REPO / "data" / "scenarios"
STATE = REPO / ".outage"            # local state, never committed (see .gitignore)
RUN = STATE / "run"                 # rendered lab files, one folder per company
REPORTS = STATE / "reports"         # postmortems
SESSION = STATE / "session.json"    # the current game
BENCH = STATE / "bench"             # AI runs: results/ (JSON) and logs/ (transcripts)


def ensure_state_dirs():
    for p in (STATE, RUN, REPORTS):
        p.mkdir(parents=True, exist_ok=True)
