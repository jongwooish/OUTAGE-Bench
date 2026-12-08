"""Scenarios: one TOML file describes one outage.

Scenario IDs are neutral (e1, n1, h1) so the list does not give the cause away.
"""
import random
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from . import paths

LEVELS = {"easy": "🟢", "normal": "🟡", "hard": "🔴"}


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
    file: Path | None = None

    @property
    def key(self):
        return f"{self.company}/{self.id}"

    @property
    def icon(self):
        return LEVELS.get(self.difficulty, "⚪")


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
