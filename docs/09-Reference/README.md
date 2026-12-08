**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 09 · Reference

> 🚧 Draft. Field names are finalized during v0.1 development.

## Scenario file (draft)

One YAML file describes one outage.

```yaml
id: garage-labs/dns-typo
difficulty: easy
requires: [dns]
ticket: "I can't reach our internal address."
inject:         # run silently by the engine
  - node: dns
    run: "<insert a typo into the zone file> && rndc reload"
randomize: [hostname, typo_position]
check:          # the checker's test
  - node: pc1
    run: "dig +short web.garage.lan"
    expect: "{{ web_ip }}"
risky_actions:  # penalties
  - "systemctl stop named"
hints:
  - "Check whether name resolution works."
  - "Validate the zone file syntax."
  - "Look at the line number reported by named-checkzone."
rootcause: "A zone file typo stopped the zone from loading (SERVFAIL)."
postmortem:
  prevention: "Run named-checkzone automatically before deploying zone changes."
```

## Versioning policy

| Version | When | Who |
|---|---|---|
| `v0.1` | first release with every feature | maintainer |
| `v0.1.x` | small fixes | maintainer |
| `v0.2+` | model changes in the Top 10 | **automatic** (after approval) |
| `v0.2+` | big changes (features, companies, seasons) | maintainer |

There are no version folders. Each version is a tag and a GitHub Release.

## Repository layout

| Path | Contents |
|---|---|
| `lab/` | host setup and lab scripts |
| `docs/` | documentation (6 languages) |
| `tools/` | repository checks (privacy, docs) |
| `CHANGELOG/` | changelog (6 languages) |
| `.github/` | issue forms, issue guide, workflows |
