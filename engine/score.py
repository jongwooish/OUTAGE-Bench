"""Scoring for human play (M1 draft; refined with risky-action penalties in M2)."""

RANKS = [(900, "S"), (750, "A"), (600, "B"), (400, "C"), (1, "D")]
GRACE = 60          # first minute is free
PER_2S = 1          # then 1 point per 2 seconds
HINT_COST = 150


def score(elapsed_s, hints, recovered=True):
    if not recovered:
        return 0, "F"
    time_pen = max(0, int(elapsed_s) - GRACE) // 2 * PER_2S
    pts = max(0, 1000 - time_pen - HINT_COST * hints)
    rank = next((r for limit, r in RANKS if pts >= limit), "D")
    return pts, rank


def fmt_time(seconds):
    s = int(seconds)
    return f"{s // 60}m {s % 60:02d}s"
