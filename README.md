<div align="center">

# 🚨 OUTAGE-Bench

### It's 3 AM. The pager is screaming. Who fixes it first?

**An infrastructure outage simulator and AI benchmark.** It builds a virtual company, breaks something on purpose, and lets people and AI models fix it under the same rules.

**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

![Status](https://img.shields.io/badge/release-v0.1-brightgreen?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-stdlib%20only-3776AB?style=for-the-badge&logo=python&logoColor=white) ![containerlab](https://img.shields.io/badge/containerlab-labs-0B7DBE?style=for-the-badge) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Debian](https://img.shields.io/badge/Debian-13-A81D33?style=for-the-badge&logo=debian&logoColor=white) ![VMware](https://img.shields.io/badge/Tested%20on-VMware%20Workstation-607078?style=for-the-badge&logo=vmware&logoColor=white) ![Languages](https://img.shields.io/badge/docs-6%20languages-8A2BE2?style=for-the-badge) [![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](LICENSE)

[🏆 Leaderboard](https://jongwooish.github.io/OUTAGE-Bench/) · [🌐 Codespaces](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1) · [📖 Step-by-step guide](docs/10-Step-by-Step/README.md) · [Documentation](#-documentation) · [Changelog](CHANGELOG/README.md) · [Report a problem](https://github.com/jongwooish/OUTAGE-Bench/issues/new/choose)

</div>

<p align="center"><img src="docs/assets/demo.gif" alt="A game in OUTAGE-Bench: ticket, check, fix, RECOVERED" width="760"></p>

> 🎉 **v0.1 - the first release.**
> Four companies and 20 hard scenarios, people and AI models under the same rules, a leaderboard with replays - in VMware, in your browser (Codespaces) or as a Windows app. CloudNine Hosting is new and still 🧪 in testing.

## Contents

- [Choose how you want to start](#-choose-how-you-want-to-start)
- [How it works](#-how-it-works)
- [Core components](#-core-components)
- [The four companies](#-the-four-companies)
- [Scoring](#-scoring)
- [AI models](#-ai-models)
- [Quick start](#-quick-start)
- [Submit to the leaderboard](#-submit-to-the-leaderboard)
- [Documentation](#-documentation)
- [Project structure](#-project-structure)
- [Roadmap](#-roadmap)
- [Safety](#-safety)
- [How to write an issue](#-how-to-write-an-issue)
- [Contributing](#-contributing)
- [Citation](#-citation)
- [License and author](#-license-and-author)

---

## 🧭 Choose how you want to start

| I want to… | Start here | Needs |
|---|---|---|
| **Set everything up from zero, slowly** | [📖 10 · Step by Step](docs/10-Step-by-Step/README.md) | a PC with 16 GB RAM, VMware Workstation |
| Fix outages myself, on a timer | [Quick start](#-quick-start) → [02 · How to Use](docs/02-How-to-Use/README.md) | a Debian 13 VM |
| Let AI models play (free local AI too) | [07 · Bench](docs/07-Bench/README.md) | the VM; Ollama or an API key |
| Connect my own agent | [07 · Bench → MCP agents](docs/07-Bench/README.md#mcp-agents) | an agent that speaks MCP |
| Just look at the results | [🏆 Leaderboard](https://jongwooish.github.io/OUTAGE-Bench/) | a browser |
| Play in the browser, or with a Windows app | [🌐 / 🪟 11 · Browser and Windows](docs/11-Browser-and-Windows/README.md) | a GitHub account, or Windows 10/11 |

## 🔄 How it works

```
 ① Virtual company     routers, switches, web, DNS, DB ... (containerlab)
 ② Scenario            what to break and how to check it (one TOML file per outage)
 ③ Engine              reset → inject the fault → start the timer
 ④ Ticket              "The website won't open"  ← all the player gets
 ⑤ Player              a person (shell) or an AI (4 tools, MCP)
 ⑥ Checker             is it really fixed? → stop the timer
 ⑦ Result              score, rank, postmortem → leaderboard
```

| A lab comes up healthy | The web screen |
|---|---|
| ![A lab comes up healthy](docs/assets/screenshots/m5-01-01-nightshift-lab-up.png) | ![The web screen](docs/assets/screenshots/m4-01-01-web-screen.png) |

## 🧩 Core components

| Component | What it is | Where |
|---|---|---|
| **Virtual companies** | containerlab topologies of real software: FRR routers, a switch, nginx, BIND9, PostgreSQL, office PCs | [`companies/`](companies) |
| **Scenarios** | one TOML file per outage: the ticket, the fault, hidden checks, hints and the answer, with seeded addresses | [`data/scenarios/`](data/scenarios) |
| **Engine** | the `outage` command: build, break, time, check, score, record and write the postmortem | [`engine/`](engine) |
| **Bench harness** | the same game for AI: four tools, the agent loop, model connections, up to 10 models per run, an MCP server | [`bench/`](bench) |
| **Web screen** | `./outage web`: models, runs, results and submissions in your browser | [`bench/web_ui/`](bench/web_ui) |
| **Leaderboard** | checked results, rebuilt automatically and published with a replay of every command | [`data/results/`](data/results) · [`site/`](site) |
| **Practice labs** | host setup, a two-router smoke test and a first practice outage | [`lab/`](lab) |

## 🏢 The four companies

| Company | Size | Focus | Status |
|---|---|---|---|
| 🏠 Garage Labs | small startup | servers and services | ✅ playable |
| 🏢 Nightshift Corp. | HQ + branch office | routing and switching | ✅ playable |
| 🏫 Maple High | school | DHCP, VLANs, directory | ✅ playable |
| 🖥 CloudNine Hosting | data center | redundancy and cascading failures | 🧪 in testing |

Five scenarios per company (2 easy, 2 normal, 1 hard), **20 in total**. The structure of each company is fixed; details such as IP ranges, host names and the exact fault location change with a **seed**, so answers cannot be memorized.

## 📊 Scoring

| Rule | Value |
|---|---|
| Start | 1000 points |
| Free time | 🟢 easy 5 min · 🟡 normal 10 min · 🔴 hard 15 min |
| After the free time | −1 point every 2 seconds |
| Each hint | −150 points |
| Each risky command | −100 points |
| Rank | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D below · F gave up |

Fixing the outage while breaking something else is not a clean win. OUTAGE-Bench catches "fixed it, but dangerously".

## 🤖 AI models

- **Recommended Top 10:** the ten highest-scoring models on OUTAGE-Bench itself, kept up to date when new models or versions are released.
- **Bring your own model:** add any model with a wizard or the web screen — no coding. Local models (Ollama, LM Studio) are detected automatically and cost nothing.
- Pick **up to 10 models per run** and compare them side by side.
- Every result records the **exact pinned model ID**, settings, date and scenario-pack version. Aliases such as `latest` are never used.

## 🚀 Quick start

You need a Debian 13 VM (4 vCPU, 8 GB RAM, 60 GB disk or more). New to VMware or Debian? Follow **[10 · Step by Step](docs/10-Step-by-Step/README.md)** instead.

Run the commands **one line at a time**:

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab, then log out and back in
./outage lab up garage-labs            # expect: Health 4/4
./outage play garage-labs --level easy # a ticket arrives, the clock starts
./outage check                         # which checks are still red?
./outage shell pc1                     # investigate and fix
./outage report                        # postmortem
```

Let a free local AI play the same outage:

```bash
./outage model list                    # Ollama models appear by themselves
./outage bench --pick                  # tick up to 10 models
./outage web --host 0.0.0.0            # or do it all in your browser
```

## 🏆 Submit to the leaderboard

1. `./outage submit` bundles your finished games (yours and your models') into one text. Nothing leaves your PC before this.
2. Paste it into the **📊 Result submission** issue form.
3. A bot re-checks the score, the recorded commands and the scenario pack, refuses keys or private data, and opens a pull request.
4. After the merge, the result appears on the **[leaderboard](https://jongwooish.github.io/OUTAGE-Bench/)** with a replay.

| Badge | Meaning |
|---|---|
| ✅ Official | run by the official automation |
| 🔁 Reproduced | a community result re-run officially with a similar outcome |
| 🟡 Community | passed the automatic checks |
| 📐 Reference | the scenario designer's own games (not ranked) |

## 📚 Documentation

| Document | What is inside |
|---|---|
| [01 · Get Started](docs/01-Get-Started/README.md) | what you need and what works today |
| [02 · How to Use](docs/02-How-to-Use/README.md) | every `outage` command and the scoring rules |
| [03 · Scenario Guide](docs/03-Scenario-Guide/README.md) | companies, scenarios and difficulty levels |
| [04 · Concepts](docs/04-Concepts/README.md) | the ideas behind the project |
| [05 · Architecture](docs/05-Architecture/README.md) | how the engine, checker and bench fit together |
| [06 · Configuration](docs/06-Configuration/README.md) | the short setup reference |
| [07 · Bench](docs/07-Bench/README.md) | AI models, the four tools, MCP, submissions, leagues |
| [08 · Troubleshooting](docs/08-Troubleshooting/README.md) | real problems met while building this |
| [09 · Reference](docs/09-Reference/README.md) | files, formats and settings |
| [10 · Step by Step](docs/10-Step-by-Step/README.md) | **from an empty PC to the leaderboard, slowly, with VMware** |
| [11 · Browser and Windows](docs/11-Browser-and-Windows/README.md) | **GitHub Codespaces, the Windows app, and official runs** |
| [Changelog](CHANGELOG/README.md) | what changed |

## 🗂 Project structure

```text
OUTAGE-Bench/
├── outage            ← the command you run
├── engine/           ← game engine: labs, scenarios, timer, checker, score, recorder, postmortem, results
├── bench/            ← AI bench: four tools, agent loop, providers, model wizard, MCP server, web screen
├── companies/        ← virtual companies (containerlab topologies and configs)
├── data/
│   ├── scenarios/    ← one TOML file per outage
│   └── results/      ← accepted leaderboard results (official, community, human)
├── site/             ← the leaderboard and replay pages (GitHub Pages)
├── lab/              ← host setup, smoke test, first practice outage
├── windows/          ← Windows app (PowerShell launcher, built into an .exe on release)
├── .devcontainer/    ← browser edition (GitHub Codespaces)
├── examples/         ← how to write your own scenario
├── tools/            ← checks and builders: docs, scenarios, privacy, results, site
├── tests/            ← unit tests (standard library only)
├── docs/             ← documentation in 6 languages
├── CHANGELOG/        ← changelog in 6 languages
└── .github/          ← issue forms, issue guide, CI, submission bot, Pages
```

## 🗺 Roadmap

| Stage | Content | Status |
|---|---|---|
| M0 | Repository skeleton, lab foundation | ✅ done |
| M1 | Lab engine + Garage Labs + CLI for people | ✅ done |
| M2 | Scenario format, seeds, scoring, postmortem + 5 scenarios | ✅ done |
| M3 | AI connection (MCP), setup wizard, local AI detection, pick up to 10 | ✅ done |
| M4 | Web screen, result submission, leaderboard, replay viewer | ✅ done |
| M5 | Remaining 3 companies + 15 scenarios + real alerts | ✅ done |
| M6 | Automation for new models, browser and Windows editions, first official run → **v0.1 release** | ✅ done |

Versions are published as **GitHub Releases only** (no version folders): `v0.1` first release · `v0.1.x` small fixes · `v0.2`, `v0.3` … model changes (**automatic**) or big changes.

## 🛡 Safety

AI players run commands **only inside the isolated virtual company**. The lab is separated from the host and from the internet, and commands are limited in scope, time and count. API keys stay on your machine and are never written to results.

## 📝 How to write an issue

Found a bug, have a scenario idea, or want a model tested? Please open an issue — any of the 6 languages is fine.

**1. Search first.** Look through [existing issues](https://github.com/jongwooish/OUTAGE-Bench/issues) and [08 · Troubleshooting](docs/08-Troubleshooting/README.md).

**2. Pick the right form.** Go to **Issues → New issue** and choose one:

| Form | When |
|---|---|
| 🐞 Bug report | something does not work as documented |
| 🧩 Scenario idea | you want to suggest an outage scenario |
| 🤖 Model test request | you want a model tested but cannot run it yourself |
| 📊 Result submission | you want your benchmark result on the leaderboard |
| 🧑‍💻 Human record | you want your own record in the human league |

**3. Write a clear title.** `[area] what happened` — for example `[lab/02-smoke-test] verify.sh shows OSPF not Full`.

**4. Include what we need to reproduce it** (for bugs):
- the command you ran and the **full** error message (copy the text, not only a screenshot)
- what you expected to happen
- your environment:

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. Add screenshots if they help.** Blur anything personal first. **6. One problem per issue.**

> ⚠️ **Never paste** API keys, passwords, tokens or the real IP addresses of your own network. Lab addresses such as `10.0.12.1` are fine.
> Security problems: do not open a public issue — see [SECURITY.md](.github/SECURITY.md).

More details: [Issue guide](.github/issue-guide/README.md)

## 🤝 Contributing

- **Scenario ideas** — use the 🧩 *Scenario idea* form, or write one yourself with [`examples/custom-scenario`](examples/custom-scenario) and check it with `python3 tools/check_scenarios.py`.
- **Translations** — every document exists in 6 languages; fixes are welcome.
- **Code** — standard-library Python only. Run `python3 -m unittest`, `python3 tools/check_docs.py` and `python3 tools/privacy_check.py` before a pull request. See [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## 📑 Citation

If you use OUTAGE-Bench in a paper or report:

```bibtex
@software{outage_bench,
  author = {Yun, Jongwoo},
  title  = {OUTAGE-Bench: an infrastructure outage simulator and AI benchmark},
  year   = {2026},
  url    = {https://github.com/jongwooish/OUTAGE-Bench}
}
```

## 📄 License and author

- Code and documentation: [MIT License](LICENSE) © 2026 Jongwoo Yun.
- Built on [containerlab](https://containerlab.dev), [FRR](https://frrouting.org), nginx, BIND9 and PostgreSQL — each keeps its own license.

**Jongwoo Yun** — [@jongwooish](https://github.com/jongwooish) · scenarios designed by a Gold Medalist, IT Network Systems, 2026 Gyeonggi Provincial Skills Competition (South Korea).
Also see [Kubernetes: ONCE UPON AN ESCAPE](https://github.com/jongwooish/Kubernetes-ONCE-UPON-AN-ESCAPE), [SteamOS-Unattended](https://github.com/jongwooish/SteamOS-Unattended) and [Claude-Squeeze](https://github.com/jongwooish/Claude-Squeeze).
