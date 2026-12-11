**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# Changelog

All notable changes are recorded here. Versions are published as GitHub Releases.

## [Unreleased]

### Added
- Repository skeleton: README, documentation in 6 languages, issue forms, issue guide.
- `lab/01-host-setup`: Debian 13 host setup (Docker Engine, containerlab, FRR image).
- `lab/02-smoke-test`: two FRR routers with OSPF and an automatic checker (`verify.sh`).
- `lab/03-first-outage`: the first practice outage with a ticket, hints and an answer.
- CI: privacy check (secrets, tokens, machine-specific paths), shellcheck, YAML, docs rules.
- `outage` command and engine: build a virtual company, inject an outage, check, hint, score, postmortem.
- Garage Labs (router, switch, web, DNS, database, office PC) with five hard scenarios (2 easy, 2 normal, 1 hard).
- Seeded address plans and domain names, per-difficulty free time, hidden scenario checks.
- Command recorder (`outage shell`, `outage run`) and a −100 point penalty for risky commands.
- `tools/check_scenarios.py` and `examples/custom-scenario`.
- AI bench: four tools, agent loop, OpenAI-compatible / Anthropic / Gemini connections, model wizard, local AI detection, `bench --pick` (up to 10), results JSON, MCP server.
- Leaderboard: one result format, `outage submit`, submission bot (issue → checked pull request), GitHub Pages leaderboard in 6 languages with replay, `outage web`.
- Docs: `10 · Step by Step` — from an empty PC to the leaderboard with VMware, slowly; README reorganized (contents, core components, project structure, contributing, citation).
- Nightshift Corp.: HQ with VLANs and a branch over a private line (OSPF, ISP uplink), 8 nodes, 5 scenarios. Node descriptions for players and agents (`nodes.toml`).
