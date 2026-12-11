**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 01 · Get Started

> 🚧 OUTAGE-Bench is preparing v0.1. This page describes what you can do today.

## What you need

| Item | Minimum | Recommended |
|---|---|---|
| Virtualization | VMware Workstation | VMware Workstation |
| Guest OS | Debian 13 (amd64) | Debian 13 (amd64) |
| CPU | 4 vCPU | 6–8 vCPU |
| Memory | 8 GB | 16 GB |
| Disk | 60 GB | 100 GB |
| Network | NAT with internet access | NAT with internet access |

> Tested: the smoke test ran on a VM with only 2 vCPU and 2 GB RAM (Debian 13.2, Docker 29.10, containerlab 0.83). The full companies will need the minimum above.

## What works today

1. **Host setup** — Docker Engine and containerlab on Debian 13.
2. **Smoke test** — two virtual routers that talk OSPF, checked automatically.
3. **First outage** — a small practice outage with a ticket, hints and an answer.

## Next

- First time with VMware or Debian? Start here, slowly: [10 · Step by Step](../../docs/10-Step-by-Step/README.md)
- Follow the step-by-step guide: [06 Configuration](../../docs/06-Configuration/README.md)
- Learn the ideas behind the project: [04 Concepts](../../docs/04-Concepts/README.md)
