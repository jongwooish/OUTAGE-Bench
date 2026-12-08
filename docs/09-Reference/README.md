**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 09 · Reference

> Scenario files are TOML, one file per outage, in `data/scenarios/<company>/<id>.toml`. Start from `examples/custom-scenario/x1.toml`.

## Scenario file

```toml
id = "e1"                      # = file name; neutral ids (e1, n1, h1)
company = "garage-labs"
difficulty = "easy"            # easy | normal | hard
ticket = "Our website is down and customers are calling."
hints = ["vague ...", "closer ...", "precise ..."]
rootcause = "..."              # shown in the postmortem
fix = "..."
prevention = "..."
risky_actions = ["rm -rf", "reboot"]
break_wait = 2                 # optional
grace = 300                    # optional

[[check]]                      # optional, extra
name = "the home page shows the real site"
node = "pc1"
run = "curl -s --max-time 5 http://web.$domain/"
contains = "Everything is fine."

[[inject]]                     # hidden
node = "web"
type = "exec"                  # exec | ns
run = "nginx -s stop"
```

| Field | Required | Meaning |
|---|---|---|
| `id` | ✅ | must match the file name; neutral, so the list does not give the cause away |
| `company` | ✅ | folder name in `companies/` |
| `difficulty` | ✅ | `easy` · `normal` · `hard` |
| `ticket` | ✅ | what the user says — no cause, no tool names |
| `hints` | ✅ | from vague to precise, 3 or more (−150 points each) |
| `rootcause` · `fix` · `prevention` | ✅ | the postmortem |
| `risky_actions` | | substrings that cost 100 points each when the player runs them |
| `break_wait` | | seconds to wait after the inject (default 2) |
| `grace` | | free time in seconds (default: easy 300, normal 600, hard 900) |
| `[[check]]` | | extra checks besides the company health checks: `expect` = exact output, `contains` = substring, neither = exit code 0 |
| `[[inject]]` | ✅ | commands that break the company. `exec` runs inside the container, `ns` runs on the host in the node's network namespace |

**TOML trap:** every top-level key must come **before** the first `[[check]]` or `[[inject]]`, or it ends up inside that table.

### Variables and the seed

`$name` in any text or command is filled from the company: `$web_ip`, `$db_ip`, `$dns_ip`, `$gw_server`, `$server_net`, `$office_net`, `$domain` … The seed of each game picks a different address plan and domain, so **never write a fixed address**. Write `$$` for a literal `$`. Shell variables such as `$i` are left alone in commands.

```bash
./outage play garage-labs --scenario e1 --seed 42   # the same seed gives the same game
```

### Check your scenario

```bash
python3 tools/check_scenarios.py data/scenarios/garage-labs/e3.toml
```

It catches missing fields, keys swallowed by a table, unknown `$variables`, unknown nodes and tickets that name the cause. CI runs it on every push.

### Rules for difficulty

1. One command never fixes it.
2. Symptom and cause sit in different places.
3. Faults are stacked: fixing one reveals the next.
4. A ticket may contain something that is not the problem.
5. Hidden checks stop shortcuts (a fake page, a bypass).

## Versioning policy

| Version | When | Who |
|---|---|---|
| `v0.1` | first release with every feature | maintainer |
| `v0.1.x` | small fixes | maintainer |
| `v0.2+` | model changes in the Top 10 | **automatic** (after approval) |
| `v0.2+` | big changes (features, companies, seasons) | maintainer |

There are no version folders. Each version is a tag and a GitHub Release.

## Repository layout

| Path | Contents |
|---|---|
| `lab/` | host setup and lab scripts |
| `docs/` | documentation (6 languages) |
| `outage` · `engine/` | the `outage` command and its engine (Python standard library only) |
| `companies/` | virtual companies: topology, config templates, health checks |
| `data/scenarios/` | scenarios, one TOML file each |
| `examples/custom-scenario/` | a commented scenario to copy |
| `tests/` | engine tests (no Docker needed) |
| `tools/` | repository checks (privacy, docs, scenarios) |
| `CHANGELOG/` | changelog (6 languages) |
| `.github/` | issue forms, issue guide, workflows |
