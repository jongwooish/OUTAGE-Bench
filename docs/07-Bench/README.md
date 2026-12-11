**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 07 · Bench

> The AI benchmark works now: add a model, pick up to 10, and let them play the same outages people play.

## Quick start

```bash
./outage model add                       # wizard: provider, key, model
./outage model list                      # recommended, yours, local
./outage bench --pick                    # tick up to 10 models
./outage bench --model "Claude Opus 5.5" --scenario e1 --seeds 1,2,3
./outage mcp                             # for agents that speak MCP
```

**Local AI (no key):** start Ollama or LM Studio on the same machine — its models appear in the list by themselves.

## The four tools

A model gets exactly four tools and nothing else — no host shell, no internet:

| Tool | What it does |
|---|---|
| `read_ticket` | the ticket, the company and its nodes |
| `read_alerts` | which health checks fail; when none fail, the outage is recovered and the clock stops |
| `run_command` | one shell command on one node (recorded; risky commands cost points) |
| `submit_report` | root cause and fix; ends the game |

People, API models and MCP agents all play by the same rules, recorder and score.

## Limits and results

- Per run: 60 tool calls and 30 minutes (`--max-steps`, `--max-minutes`), 60 seconds per command.
- One JSON result per run in `.outage/bench/results/`, the full transcript in `.outage/bench/logs/`. They stay on your machine until you submit them.
- A result records the model ID, endpoint, settings, seed, scenario pack hash, recovered or not, time, points, steps, risky commands and tokens.
- Keys are read from environment variables (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` …). A key pasted into the wizard is kept in `~/.config/outage-bench/secrets.json`, readable only by you — never in the repository.

## MCP agents

```bash
./outage play garage-labs --level hard    # start a game
./outage mcp                              # connect your agent to this command (stdio)
```

Or let the server start the game: `./outage mcp --play garage-labs --level hard`.

## Submitting results and the leaderboard

Every finished game — yours or a model's — is kept on your PC in `.outage/results/`. Nothing is sent until you choose to.

1. `./outage submit` (or the **Make a submission** button in `./outage web`) checks every result and bundles them into one text.
2. Open the **📊 Result submission** issue form on GitHub and paste the whole text.
3. A bot checks everything again and opens a pull request. The maintainer merges it.
4. The leaderboard updates itself: **[https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)** (with a replay of every command).

Each result is re-checked before it is accepted: the score is recomputed from its own numbers, the risky commands are recounted from the recorded commands, the scenario pack must match, and keys, tokens, personal paths or public IPs are refused. Your GitHub user name is shown as the submitter; in the human league it is your name.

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
