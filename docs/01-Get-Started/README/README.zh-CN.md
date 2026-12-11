[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 01 · 入门

> 🚧 OUTAGE-Bench 正在准备 v0.1。本页介绍目前可以做的事情。

## 所需条件

| 项目 | 最低 | 推荐 |
|---|---|---|
| 虚拟化 | VMware Workstation | VMware Workstation |
| 客户机操作系统 | Debian 13 (amd64) | Debian 13 (amd64) |
| CPU | 4 vCPU | 6–8 vCPU |
| 内存 | 8 GB | 16 GB |
| 磁盘 | 60 GB | 100 GB |
| 网络 | 可访问互联网的 NAT | 可访问互联网的 NAT |

> 实测：冒烟测试在只有 2 vCPU、2 GB 内存的虚拟机上也能运行 (Debian 13.2、Docker 29.10、containerlab 0.83)。完整的公司环境需要上面的最低配置。

## 现在可以做的

1. **宿主机设置** — 在 Debian 13 上安装 Docker Engine 和 containerlab
2. **冒烟测试** — 通过 OSPF 互联的两台虚拟路由器，并自动检查
3. **第一个故障** — 带工单、提示和答案的小型练习故障

## 下一步

- 第一次用 VMware 或 Debian？从这里慢慢开始：[10 · 一步一步](../../../docs/10-Step-by-Step/README/README.zh-CN.md)
- 分步指南：[06 Configuration](../../../docs/06-Configuration/README/README.zh-CN.md)
- 项目背后的理念：[04 概念](../../../docs/04-Concepts/README/README.zh-CN.md)
