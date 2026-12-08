"""Scoring for human play (M1 draft; refined with risky-action penalties in M2)."""

RANKS = [(900, "S"), (750, "A"), (600, "B"), (400, "C"), (1, "D")]
GRACE = 60          # default free time; scenarios set their own by difficulty
PER_2S = 1          # then 1 point per 2 seconds
HINT_COST = 150
RISKY_COST = 100    # per risky command (rm -rf, reboot, flushing every route ...)


def score(elapsed_s, hints, recovered=True, grace=GRACE, risky=0):
    if not recovered:
        return 0, "F"
    time_pen = max(0, int(elapsed_s) - grace) // 2 * PER_2S
    pts = max(0, 1000 - time_pen - HINT_COST * hints - RISKY_COST * risky)
    rank = next((r for limit, r in RANKS if pts >= limit), "D")
    return pts, rank


def fmt_time(seconds):
    s = int(seconds)
    return f"{s // 60}m {s % 60:02d}s"
