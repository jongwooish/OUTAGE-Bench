"""The current game, saved as JSON so every `outage` command can pick it up."""
import json
import time
from dataclasses import asdict, dataclass, field

from . import paths


@dataclass
class Session:
    company: str
    scenario: str
    seed: int
    started_at: float
    status: str = "running"         # running | recovered | gave_up | void
    hints_used: int = 0
    finished_at: float | None = None
    points: int | None = None
    rank: str | None = None
    report: str | None = None
    events: list = field(default_factory=list)
    lab_id: str = ""                # container IDs when the outage was injected
    risky: list = field(default_factory=list)   # risky commands the player ran
    seen: dict = field(default_factory=dict)    # history lines already recorded, per node

    def log(self, kind, msg, now=None):
        self.events.append({"t": now if now is not None else time.time(), "type": kind, "msg": msg})

    def elapsed(self, now=None):
        end = self.finished_at or (now if now is not None else time.time())
        return end - self.started_at

    def save(self):
        paths.ensure_state_dirs()
        paths.SESSION.write_text(json.dumps(asdict(self), indent=2, ensure_ascii=False), encoding="utf-8")


def load():
    if not paths.SESSION.exists():
        return None
    return Session(**json.loads(paths.SESSION.read_text(encoding="utf-8")))
