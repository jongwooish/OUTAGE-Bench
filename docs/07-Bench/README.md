**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 07 · Bench

> 🚧 The AI benchmark arrives during v0.1 development. This page explains the rules.

## Leagues

| League | Compares |
|---|---|
| 🧠 Model league (main) | models with the same tools and rules |
| 🧑‍💻 Human league | people — the baseline that makes AI scores meaningful |
| 🛠 Agent league (later) | whole products such as coding agents, connected through MCP |

The scenario designer's own record is shown as a *reference record*, because a designer already knows the answers.

## Recommended Top 10

- The ten models with the **highest OUTAGE-Bench scores**.
- A new version of a model already in the list replaces the old version.
- A new model enters if it scores inside the top 10; the 11th leaves. Otherwise its result is only recorded.
- Old results are never deleted.

## Choosing models

- Tick models from the Recommended Top 10 and add your own — **up to 10 per run**.
- Keys are asked only for the providers you picked, or use one OpenRouter key for all.
- Local models (Ollama, LM Studio) need no key.
- The expected number of runs is shown before you start.

## Version pinning

- Only pinned model IDs (with a version or date). Aliases like `latest` are replaced by the real ID.
- Each result records: provider, model ID, settings, endpoint, date, OUTAGE-Bench version, scenario pack (+hash), seed, company, scenario and scores.
- Scores are compared only within the same scenario pack.

## Automation for new models

```
detect daily → classify (new version / new model) → pull request
→ maintainer approves → smoke run (3 easy scenarios) → full run
→ Top 10 updated → minor version +1 → changelog in 6 languages → release → leaderboard
```

## Trust badges

| Badge | Meaning |
|---|---|
| ✅ Official | run by the official automation |
| 🔁 Reproduced | a community result re-run officially with a similar outcome |
| 🟡 Community | passed automatic checks, not reproduced yet |
