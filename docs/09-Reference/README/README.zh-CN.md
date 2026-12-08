[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 09 · 参考

> 🚧 草案。字段名将在 v0.1 开发期间确定。

## 场景文件 (草案)

一个 YAML 文件描述一个故障。

```yaml
id: garage-labs/dns-typo
difficulty: easy
requires: [dns]
ticket: "访问不了公司内部地址。"
inject:         # 由引擎悄悄执行
  - node: dns
    run: "<在区域文件中插入错字> && rndc reload"
randomize: [hostname, typo_position]
check:          # 评分器的测试
  - node: pc1
    run: "dig +short web.garage.lan"
    expect: "{{ web_ip }}"
risky_actions:  # 扣分项
  - "systemctl stop named"
hints:
  - "先检查域名解析是否正常。"
  - "检查区域文件的语法。"
  - "看看 named-checkzone 报告的行号。"
rootcause: "区域文件中的错字导致区域无法加载 (SERVFAIL)"
postmortem:
  prevention: "在部署区域变更前自动运行 named-checkzone"
```

## 版本规则

| 版本 | 时机 | 负责人 |
|---|---|---|
| `v0.1` | 包含所有功能的首个版本 | 维护者 |
| `v0.1.x` | 小修复 | 维护者 |
| `v0.2+` | Top 10 中的模型变更 | **自动** (批准后) |
| `v0.2+` | 重大变更 (功能、公司、赛季) | 维护者 |

没有按版本划分的文件夹。每个版本就是一个标签和一个 GitHub Release。

## 仓库结构

| 路径 | 内容 |
|---|---|
| `lab/` | 宿主机设置和实验环境脚本 |
| `docs/` | 文档 (6 种语言) |
| `tools/` | 仓库检查 (隐私、文档) |
| `CHANGELOG/` | 更新日志 (6 种语言) |
| `.github/` | Issue 表单、Issue 指南、工作流 |
