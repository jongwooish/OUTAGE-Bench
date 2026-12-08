**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 05 · Architecture

> 🚧 Planned design for v0.1. Parts marked *now* already exist.

```
outage (CLI / web screen)
 ├─ lobby      creates a private lab for every session
 ├─ lab        deploys, resets and removes containerlab topologies   (now: lab/)
 ├─ engine     scenario → seed → inject → timer → judge (Python standard library only)
 ├─ checker    collects state with docker exec and compares it        (now: verify.sh)
 ├─ recorder   logs every command, removes user names, paths and real IPs
 ├─ reporter   writes the postmortem
 └─ web        model picker, keys, runs, comparison, submission, replay viewer
bench/
 ├─ mcp-server the only 4 tools an AI can use:
 │             run_command, read_ticket, read_alerts, submit_report
 ├─ providers  OpenAI-compatible / Anthropic / Gemini, model lists, local AI detection
 ├─ runner     models (max 10) × 20 scenarios × seeds
 ├─ roster     Recommended Top 10
 ├─ watch      detects new models and versions
 └─ results    result JSON (never deleted)
```

## Design rules

- **Answers live on the server.** Fault details, root causes and seeds are never shown to the player — person or AI.
- **Every session gets its own lab.** One session cannot affect another.
- **Reset is always possible.** Any mistake can be undone by resetting the lab.
- **The engine uses only the Python standard library.** The AI part (`bench/`) may use extra libraries.

## Editions (planned)

| Edition | What it is |
|---|---|
| Lab | Linux VM + install script (play and benchmark) |
| OVA | ready-made VM for VMware |
| Web | leaderboard and replay viewer in the browser (watch only) |
