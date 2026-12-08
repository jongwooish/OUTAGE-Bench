**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 04 · Concepts

## One sentence
Build a company network, break it on purpose, let people and AI fix it under the same conditions, and publish who fixes it better.

## The car-repair analogy

| Repair test center | OUTAGE-Bench |
|---|---|
| 🚗 test car | virtual company |
| 🃏 fault card ("pull one wire") | scenario |
| 🧑‍⚖️ examiner who resets the car and breaks it | engine |
| 🔍 inspector who tries to start the car | checker |
| 📹 CCTV | recorder (every command is logged) |
| 🧰 the robot's toolbox | 4 MCP tools for AI |
| 📋 notice board | leaderboard |

## Key ideas

**Benchmark** — every player gets the same company, the same fault and the same checker. Only then can scores be compared.

**Isolation** — AI players act only inside the virtual company. They cannot touch the host or the internet.

**Seed** — like a world seed in a game: the same seed always creates the same problem. All AI models in a season use the same seeds; people practicing get a new seed every time.

**Pinned versions** — results always name the exact model ID, never an alias like `latest`.

**Public record** — results are JSON files in this repository. Anyone can read them; new results arrive through reviewed pull requests.

**Automation** — when a new model or version appears, the repository detects it, runs the benchmark after approval, updates the Top 10 and publishes a new release.
