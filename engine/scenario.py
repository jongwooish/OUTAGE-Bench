"""Scenarios: one TOML file describes one outage.

Scenario IDs are neutral (e1, n1, h1) so the list does not give the cause away.
"""
import random
import string
import tomllib
from dataclasses import dataclass, field, replace
from pathlib import Path

from . import paths

LEVELS = {"easy": "🟢", "normal": "🟡", "hard": "🔴"}
# Free time before time penalties start, per difficulty (seconds).
GRACE = {"easy": 300, "normal": 600, "hard": 900}


@dataclass
class Scenario:
    id: str
    company: str
    difficulty: str
    ticket: str
    inject: list
    hints: list = field(default_factory=list)
    rootcause: str = ""
    fix: str = ""
    prevention: str = ""
    risky: list = field(default_factory=list)
    break_wait: float = 2.0
    grace: int = 0
    checks: list = field(default_factory=list)
    file: Path | None = None

    @property
    def key(self):
        return f"{self.company}/{self.id}"

    @property
    def icon(self):
        return LEVELS.get(self.difficulty, "⚪")

    def filled(self, values):
        """The texts a player reads, with this game's addresses and names ($web_ip, $domain)."""
        f = lambda t: string.Template(t).safe_substitute(values)
        return replace(self, ticket=f(self.ticket), hints=[f(h) for h in self.hints],
                       rootcause=f(self.rootcause), fix=f(self.fix), prevention=f(self.prevention))


def load_file(path):
    d = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    if d.get("difficulty") not in LEVELS:
        raise ValueError(f"{path}: difficulty must be one of {', '.join(LEVELS)}")
    if not d.get("inject"):
        raise ValueError(f"{path}: at least one [[inject]] step is required")
    return Scenario(
        id=d["id"],
        company=d["company"],
        difficulty=d["difficulty"],
        ticket=d["ticket"],
        inject=d["inject"],
        hints=d.get("hints", []),
        rootcause=d.get("rootcause", ""),
        fix=d.get("fix", ""),
        prevention=d.get("prevention", ""),
        risky=d.get("risky_actions", []),
        break_wait=float(d.get("break_wait", 2.0)),
        grace=int(d.get("grace", GRACE[d["difficulty"]])),
        checks=d.get("check", []),
        file=Path(path),
    )


def for_company(company):
    folder = paths.SCENARIOS / company
    if not folder.exists():
        return []
    return sorted((load_file(p) for p in folder.glob("*.toml")), key=lambda s: s.id)


def pick(company, scenario_id=None, level=None, seed=None):
    items = for_company(company)
    if scenario_id:
        for s in items:
            if s.id == scenario_id:
                return s
        raise KeyError(f"unknown scenario: {company}/{scenario_id}")
    if level:
        items = [s for s in items if s.difficulty == level]
    if not items:
        raise KeyError(f"no scenarios for {company}" + (f" at level {level}" if level else ""))
    return random.Random(seed).choice(items)
