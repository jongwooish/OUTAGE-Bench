**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 02 · How to Use

> 🚧 Commands marked *planned* arrive during v0.1 development.

## Available now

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
| `outage lab up <company>` | start a virtual company |
| `outage play <company> --level easy` | play a scenario |
| `outage play --random` | random call-out: unknown company, unknown outage |
| `outage hint` | show the next hint (costs points) |
| `outage check` | ask the checker whether it is fixed |
| `outage report` | show the postmortem |
| `outage model add` | add an AI model with a wizard (no coding) |
| `outage bench --pick` | pick up to 10 models and run the benchmark |
| `outage web` | open the web screen in your browser |
