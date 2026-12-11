**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 🚨 OUTAGE-Bench

### It's 3 AM. The pager is screaming. Who fixes it first?

> 🚧 **Under development — preparing v0.1.**
> Today you can play Garage Labs (5 hard scenarios), let AI models play the same outages, and submit results to the leaderboard. See [Quick start](#-quick-start-available-now).

🏆 **Leaderboard:** [https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)

**OUTAGE-Bench** is an **infrastructure outage simulator and AI benchmark**.
It builds a virtual company network, **breaks something on purpose**, and lets people and AI models try to fix it under the same conditions.

- 🧑‍💻 **For people:** an on-call practice range — a timer, a score, a rank and an automatic postmortem.
- 🤖 **For AI models:** an exam — the same tickets, the same tools and the same checker for every model, with a public leaderboard.

## 🧭 How it works

```
 ① Virtual company     routers, switches, web, DNS, DB ... (containerlab)
 ② Scenario            what to break and how to check it (one YAML file per outage)
 ③ Engine              reset → inject the fault → start the timer
 ④ Ticket              "The website won't open"  ← all the player gets
 ⑤ Player              a person (SSH) or an AI (4 MCP tools)
 ⑥ Checker             is it really fixed? → stop the timer
 ⑦ Result              score, rank, postmortem → leaderboard
```

## 🏢 The four companies

| Company | Size | Focus |
|---|---|---|
| 🏠 Garage Labs | small startup | servers and services |
| 🏢 Nightshift Corp. | HQ + branch office | routing and switching |
| 🏫 Maple High | school | DHCP, VLANs, directory |
| 🖥 CloudNine Hosting | data center | redundancy and cascading failures |

Five scenarios per company (2 easy, 2 normal, 1 hard), **20 in total**. The structure of each company is fixed; details such as IP ranges, host names and the exact fault location change with a **seed**, so answers cannot be memorized.

## 📊 Scoring

✅ recovered · ⏱ time · 🔍 number of commands · ⚠️ **risky actions** (penalty) · 🧠 root-cause accuracy · 💰 cost per scenario (AI)

Fixing the outage while breaking something else is not a clean win. OUTAGE-Bench catches "fixed it, but dangerously".

## 🤖 AI models

- **Recommended Top 10:** the ten highest-scoring models on OUTAGE-Bench itself. Kept up to date automatically when new models or versions are released.
- **Bring your own model:** add any model with a setup wizard or the web screen — no coding. Local models (Ollama, LM Studio) are detected automatically.
- Pick **up to 10 models per run** and compare them side by side.
- Every result records the **exact pinned model ID**, settings, date and scenario-pack version. Aliases such as `latest` are never used.

## 🚀 Quick start (available now)

You need VMware Workstation and a Debian 13 VM (4 vCPU, 8 GB RAM, 60 GB disk or more).

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab
# log out and log back in, then:
bash lab/02-smoke-test/deploy.sh        # two virtual routers
bash lab/02-smoke-test/verify.sh        # expect: PASS 6 / FAIL 0
bash lab/03-first-outage/break.sh       # your first outage
```

Then build your first virtual company and play:

```bash
./outage lab up garage-labs            # expect: Health 4/4
./outage play garage-labs --level easy # a ticket arrives
./outage check                         # fixed yet?
```

Step-by-step guide: [Configuration](docs/06-Configuration/README.md)

## 🗺 Roadmap

| Stage | Content | Status |
|---|---|---|
| M0 | Repository skeleton, lab foundation | ✅ done |
| M1 | Lab engine + Garage Labs + CLI for people | ✅ done |
| M2 | Scenario format, seeds, scoring, postmortem + 5 scenarios | ✅ done |
| M3 | AI connection (MCP), setup wizard, local AI detection, pick up to 10 | 🟢 in progress |
| M4 | Web screen, result submission, leaderboard, replay viewer | 🟢 in progress |
| M5 | Remaining 3 companies + 15 scenarios + real alerts | ⬜ |
| M6 | Automation for new models, first official run → **v0.1 release** | ⬜ |

## 🏷 Versions

Versions are separated by **GitHub Releases only** (no version folders).

- `v0.1` — first release with every feature
- `v0.1.1`, `v0.1.2` … — small fixes
- `v0.2`, `v0.3` … — model changes (**automatic**) or big changes

## 📚 Documentation

| | |
|---|---|
| [01 Get Started](docs/01-Get-Started/README.md) | [06 Configuration](docs/06-Configuration/README.md) |
| [02 How to Use](docs/02-How-to-Use/README.md) | [07 Bench](docs/07-Bench/README.md) |
| [03 Scenario Guide](docs/03-Scenario-Guide/README.md) | [08 Troubleshooting](docs/08-Troubleshooting/README.md) |
| [04 Concepts](docs/04-Concepts/README.md) | [09 Reference](docs/09-Reference/README.md) |
| [05 Architecture](docs/05-Architecture/README.md) | [Changelog](CHANGELOG/README.md) |

## 🛡 Safety

AI players run commands **only inside the isolated virtual company**. The lab is separated from the host and from the internet, and commands are limited in scope, time and count.

## 👤 Author

Scenarios designed by **Jongwoo Yun** — Gold Medalist, IT Network Systems, 2026 Gyeonggi Provincial Skills Competition (South Korea).

## 📄 License

[MIT](LICENSE)

## 📝 How to write an issue

Found a bug, have a scenario idea, or want a model tested? Please open an issue — it helps a lot.

**1. Search first.** Look through [existing issues](https://github.com/jongwooish/OUTAGE-Bench/issues) to see if someone already reported it.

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

**5. Add screenshots if they help.** Blur anything personal first.

**6. One problem per issue.** Two different problems → two issues.

> ⚠️ **Never paste** API keys, passwords, tokens or the real IP addresses of your own network. Lab addresses such as `10.0.12.1` are fine.
> Security problems: do not open a public issue — see [SECURITY.md](.github/SECURITY.md).

More details: [Issue guide](.github/issue-guide/README.md)
