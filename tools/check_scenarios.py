#!/usr/bin/env python3
"""Check scenario files before they are committed.

    python3 tools/check_scenarios.py                 # every scenario in data/scenarios/
    python3 tools/check_scenarios.py path/to/x.toml  # one file (e.g. your new scenario)

It loads each scenario the way the engine does and looks for the mistakes that are
easy to make: missing fields, keys swallowed by an [[inject]] table, unknown $variables,
nodes that do not exist, and tickets that give the cause away.
"""
import string
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine import company, paths, scenario  # noqa: E402

REQUIRED = ["id", "company", "difficulty", "ticket", "hints", "rootcause", "fix", "prevention"]
TOP_LEVEL = set(REQUIRED) | {"risky_actions", "break_wait", "grace", "check", "inject"}
INJECT_KEYS = {"node", "run", "type"}
CHECK_KEYS = {"name", "node", "run", "expect", "contains"}
# Words that name a cause. A ticket is written by a user, who does not know these.
GIVEAWAYS = ["nginx", "bind", "mtu", "blackhole", "route", "routing", "zone", "semicolon",
             "permission", "chmod", "arp", "mac ", "hosts", "neighbor", "gateway", "dns record",
             "vlan", "ospf", "firewall", "iptables", "nftables", "certificate"]
MIX = {"easy": 2, "normal": 2, "hard": 1}


def unknown_vars(text, known):
    """$names in text that the company does not define (shell names like $i are allowed in run)."""
    ids = set()
    for m in string.Template.pattern.finditer(text):
        name = m.group("named") or m.group("braced")
        if name:
            ids.add(name)
    return sorted(ids - known)


def check_file(path):
    errors, warnings = [], []
    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    for key in REQUIRED:
        if key not in raw:
            errors.append(f"missing '{key}'")
    for key in raw:
        if key not in TOP_LEVEL:
            warnings.append(f"unknown key '{key}'")
    for i, step in enumerate(raw.get("inject", []), 1):
        extra = set(step) - INJECT_KEYS
        if extra:
            errors.append(f"[[inject]] #{i} has {sorted(extra)} - top-level keys must come before every [[...]] table")
        if step.get("type", "exec") not in ("exec", "ns"):
            errors.append(f"[[inject]] #{i}: type must be exec or ns")
    for i, chk in enumerate(raw.get("check", []), 1):
        extra = set(chk) - CHECK_KEYS
        if extra:
            errors.append(f"[[check]] #{i} has {sorted(extra)} - top-level keys must come before every [[...]] table")
    if errors:
        return errors, warnings

    try:
        sc = scenario.load_file(path)
    except (ValueError, KeyError) as exc:
        return [str(exc)], warnings
    if path.stem != sc.id:
        errors.append(f"file name '{path.name}' should be '{sc.id}.toml'")
    try:
        c = company.load(sc.company)
    except FileNotFoundError:
        return errors + [f"unknown company '{sc.company}'"], warnings
    if path.parent.name != c.name:
        warnings.append(f"put it in data/scenarios/{c.name}/")

    known = set(c.values()) - {"run"}
    nodes = {s["node"] for s in c.setup} | set(c.shell_nodes)
    for step in sc.inject:
        if step.get("node") not in nodes:
            errors.append(f"inject node '{step.get('node')}' is not a node of {c.name}")
    for chk in sc.checks:
        if chk.get("node") not in nodes:
            errors.append(f"check node '{chk.get('node')}' is not a node of {c.name}")
    for label, text in [("ticket", sc.ticket), ("rootcause", sc.rootcause), ("fix", sc.fix),
                        ("prevention", sc.prevention)] + [(f"hint {i}", h) for i, h in enumerate(sc.hints, 1)]:
        bad = unknown_vars(text, known)
        if bad:
            errors.append(f"{label}: unknown variable(s) {', '.join('$' + b for b in bad)} (write $$ for a literal $)")
    lower = sc.ticket.lower()
    for word in GIVEAWAYS:
        if word in lower:
            errors.append(f"ticket names a cause ('{word.strip()}') - write it as the user would")
    if len(sc.hints) < 3:
        warnings.append("give at least 3 hints, from vague to precise")
    if not sc.risky:
        warnings.append("no risky_actions listed")
    if len(sc.inject) < 2 and sc.difficulty != "easy":
        warnings.append(f"a {sc.difficulty} scenario usually stacks more than one fault")
    return errors, warnings


def main(argv):
    files = [Path(a) for a in argv] or sorted(paths.SCENARIOS.glob("*/*.toml"))
    failed = 0
    for f in files:
        errors, warnings = check_file(f)
        status = "FAIL" if errors else ("WARN" if warnings else "ok  ")
        try:
            shown = f.resolve().relative_to(paths.REPO)
        except ValueError:
            shown = f.name
        print(f"[{status}] {shown}")
        for e in errors:
            print(f"        error:   {e}")
        for w in warnings:
            print(f"        warning: {w}")
        failed += bool(errors)
    if not argv:
        for name in company.available():
            levels = [s.difficulty for s in scenario.for_company(name)]
            mix = {lv: levels.count(lv) for lv in MIX}
            if levels and mix != MIX:
                print(f"[note] {name}: {mix} (target: 2 easy, 2 normal, 1 hard)")
    print(f"{len(files)} scenario file(s), {failed} with errors")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
