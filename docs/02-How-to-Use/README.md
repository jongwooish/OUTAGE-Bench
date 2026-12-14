**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 02 · How to Use

> 🚧 Commands marked *planned* arrive during v0.1 development. Run every command from the repository folder (`~/OUTAGE-Bench`), **one line at a time**.

## Available now — the `outage` command

| Command | What it does |
|---|---|
| `./outage list` | list companies and scenarios (tickets only, never causes) |
| `./outage lab up [company]` | build a virtual company and wait until it is healthy |
| `./outage lab down` · `lab reset` · `lab status` | remove it · rebuild it clean · show its state |
| `./outage play <company> --level easy\|normal\|hard` | reset the company, break something at that level, show the ticket |
| `./outage play <company> --scenario e1 --seed 42` | play one exact scenario; the same seed gives the same game |
| `./outage check` | ask the checker: recovered? (shows which checks are still red) |
| `./outage hint` | show the next hint (−150 points each) |
| `./outage giveup` | end the game and show the root cause |
| `./outage report` | show the postmortem of the last finished game |
| `./outage shell <node>` | open a shell on a node (pc1, gw, sw, web, dns, db) |
| `./outage run <node> <command>` | run one command on a node (recorded) |
| `./outage status` | show the current game |
| `./outage model add` · `model list` · `model remove --name <name>` | add AI models with a wizard (no coding), list them, remove one |
| `./outage bench --pick` | tick up to 10 models and let them play |
| `./outage bench --model <name> --scenario e1 --seeds 1,2,3` | run chosen models, scenarios and seeds |
| `./outage mcp` | serve the four tools over MCP for outside agents |
| `./outage web` | web screen: models, runs, results, submit (`--host 0.0.0.0` to open it from the PC that runs the VM) |
| `./outage submit` | bundle finished games for the leaderboard (`--list` to see them first) |

### Scoring

| Rule | Value |
|---|---|
| Start | 1000 points |
| Free time | 🟢 easy 5 min · 🟡 normal 10 min · 🔴 hard 15 min |
| After the free time | −1 point every 2 seconds |
| Each hint | −150 points |
| Each risky command | −100 points |
| Rank | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D below · F gave up |

If the lab is rebuilt during a game (`lab up` / `lab reset`), the run does not count.

Commands you run through `./outage shell` or `./outage run` are recorded in the postmortem timeline. Every game picks its own address plan and domain from the seed; use `--seed` to replay the same game.

## What a game looks like

A ticket arrives, and `./outage check` shows which checks are still red:

![What a game looks like](../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

And when every check is green - time, hints and points:

![RECOVERED](../assets/screenshots/m1-01-07-recovered-score.png)

## Lab basics (v0.0)

| Command | What it does |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | installs Docker and containerlab |
| `bash lab/02-smoke-test/deploy.sh` | starts two virtual routers |
| `bash lab/02-smoke-test/verify.sh` | checks the lab (expect PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | removes the lab |
| `bash lab/03-first-outage/break.sh` | starts the practice outage |
| `bash lab/03-first-outage/check.sh` | checks your fix and shows the time |

## Planned (v0.1)

| Command | What it will do |
|---|---|
| `outage play --random` | random call-out: unknown company, unknown outage |
