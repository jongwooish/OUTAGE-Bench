<div align="center">

# 🚨 OUTAGE-Bench

### 凌晨三点，传呼机响个不停。谁会先把它修好？

**一个基础设施故障模拟器，也是一个 AI 基准测试。** 它搭建一家虚拟公司，故意弄坏某个地方，让人和 AI 模型在同样的规则下修复。

[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

![Status](https://img.shields.io/badge/release-v0.1-brightgreen?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-stdlib%20only-3776AB?style=for-the-badge&logo=python&logoColor=white) ![containerlab](https://img.shields.io/badge/containerlab-labs-0B7DBE?style=for-the-badge) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Debian](https://img.shields.io/badge/Debian-13-A81D33?style=for-the-badge&logo=debian&logoColor=white) ![VMware](https://img.shields.io/badge/Tested%20on-VMware%20Workstation-607078?style=for-the-badge&logo=vmware&logoColor=white) ![Languages](https://img.shields.io/badge/docs-6%20languages-8A2BE2?style=for-the-badge) [![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](../LICENSE)

[🏆 排行榜](https://jongwooish.github.io/OUTAGE-Bench/) · [🌐 Codespaces](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1) · [📖 一步一步](../docs/10-Step-by-Step/README/README.zh-CN.md) · [文档](#-文档) · [更新日志](../CHANGELOG/README/README.zh-CN.md) · [报告问题](https://github.com/jongwooish/OUTAGE-Bench/issues/new/choose)

</div>

<p align="center"><img src="../docs/assets/demo.gif" alt="OUTAGE-Bench 的一局：工单、检查、修复、RECOVERED" width="760"></p>

> 🎉 **v0.1 —— 首个版本。**
> 四家公司和 20 个困难场景，人和 AI 模型遵守同样的规则，带回放的排行榜——可在 VMware、浏览器（Codespaces）或 Windows 应用中使用。CloudNine Hosting 是新加入的，仍在 🧪 测试中。

## 目录

- [选择开始方式](#-选择开始方式)
- [工作原理](#-工作原理)
- [核心组件](#-核心组件)
- [四家虚拟公司](#-四家虚拟公司)
- [计分](#-计分)
- [AI 模型](#-ai-模型)
- [快速开始](#-快速开始)
- [提交到排行榜](#-提交到排行榜)
- [文档](#-文档)
- [项目结构](#-项目结构)
- [路线图](#-路线图)
- [安全](#-安全)
- [如何写 Issue](#-如何写-issue)
- [参与贡献](#-参与贡献)
- [引用](#-引用)
- [许可证与作者](#-许可证与作者)

---

## 🧭 选择开始方式

| 我想… | 从这里开始 | 需要 |
|---|---|---|
| **从零开始，慢慢把一切装好** | [📖 10 · 一步一步](../docs/10-Step-by-Step/README/README.zh-CN.md) | 16 GB 内存的电脑、VMware Workstation |
| 自己计时修复故障 | [快速开始](#-快速开始) → [02 使用方法](../docs/02-How-to-Use/README/README.zh-CN.md) | 一台 Debian 13 虚拟机 |
| 让 AI 模型来解（包括免费的本地 AI） | [07 基准测试](../docs/07-Bench/README/README.zh-CN.md) | 虚拟机；Ollama 或 API 密钥 |
| 接入我自己的智能体 | [07 基准测试 → MCP](../docs/07-Bench/README/README.zh-CN.md) | 支持 MCP 的智能体 |
| 只看结果 | [🏆 排行榜](https://jongwooish.github.io/OUTAGE-Bench/) | 浏览器 |
| 在浏览器中，或用 Windows 应用玩 | [🌐 / 🪟 11 · 浏览器和 Windows](../docs/11-Browser-and-Windows/README/README.zh-CN.md) | GitHub 账号，或 Windows 10/11 |

## 🔄 工作原理

```
 ① 虚拟公司      路由器、交换机、Web、DNS、数据库 ... (containerlab)
 ② 场景          弄坏什么、如何检查 (一个故障 = 一个 TOML 文件)
 ③ 引擎          重置 → 注入故障 → 开始计时
 ④ 工单          "网站打不开"  ← 参赛者只拿到这个
 ⑤ 参赛者        人 (shell) 或 AI (4 个工具，MCP)
 ⑥ 检查器        真的修好了吗？ → 停止计时
 ⑦ 结果          分数、等级、事后复盘 → 排行榜
```

| 健康启动的实验环境 | 网页界面 |
|---|---|
| ![健康启动的实验环境](../docs/assets/screenshots/m5-01-01-nightshift-lab-up.png) | ![网页界面](../docs/assets/screenshots/m4-01-01-web-screen.png) |

## 🧩 核心组件

| 组件 | 是什么 | 位置 |
|---|---|---|
| **虚拟公司** | 用真实软件搭建的 containerlab 拓扑：FRR 路由器、交换机、nginx、BIND9、PostgreSQL、办公电脑 | [`companies/`](../companies) |
| **场景** | 一个故障一个 TOML 文件：工单、故障、隐藏检查、提示和答案，地址由种子生成 | [`data/scenarios/`](../data/scenarios) |
| **引擎** | `outage` 命令：搭建、破坏、计时、检查、计分、记录并写事后复盘 | [`engine/`](../engine) |
| **基准测试框架** | 给 AI 的同一局游戏：四个工具、智能体循环、模型连接、每次最多 10 个模型、MCP 服务器 | [`bench/`](../bench) |
| **网页界面** | `./outage web`：在浏览器中管理模型、运行、结果和提交 | [`bench/web_ui/`](../bench/web_ui) |
| **排行榜** | 通过检查的结果，自动重建并附带每条命令的回放发布 | [`data/results/`](../data/results) · [`site/`](../site) |
| **练习实验** | 主机安装、双路由器冒烟测试、第一个练习故障 | [`lab/`](../lab) |

## 🏢 四家虚拟公司

| 公司 | 规模 | 重点 | 状态 |
|---|---|---|---|
| 🏠 Garage Labs | 小型创业公司 | 服务器和服务 | ✅ 可以玩 |
| 🏢 Nightshift Corp. | 总部 + 分部 | 路由与交换 | ✅ 可以玩 |
| 🏫 Maple High | 学校 | DHCP、VLAN、目录服务 | ✅ 可以玩 |
| 🖥 CloudNine Hosting | 数据中心 | 冗余与连锁故障 | 🧪 测试中 |

每家公司 5 个场景（easy 2、normal 2、hard 1），**共 20 个**。公司结构固定；IP 段、主机名、故障的确切位置等细节随 **种子** 变化，所以无法背答案。

## 📊 计分

| 规则 | 值 |
|---|---|
| 起始 | 1000 分 |
| 免费时间 | 🟢 easy 5 分钟 · 🟡 normal 10 分钟 · 🔴 hard 15 分钟 |
| 免费时间之后 | 每 2 秒 −1 分 |
| 每条提示 | −150 分 |
| 每条危险命令 | −100 分 |
| 等级 | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D 更低 · F 放弃 |

修好了故障却弄坏了别的东西，不算干净的胜利。OUTAGE-Bench 能识别“修好了，但修得很危险”。

## 🤖 AI 模型

- **推荐 Top 10：** 在 OUTAGE-Bench 上得分最高的十个模型，新模型或新版本发布时自动更新。
- **自带模型：** 用向导或网页界面添加任何模型，无需写代码。本地模型（Ollama、LM Studio）会被自动发现，而且不花钱。
- 每次运行 **最多选择 10 个模型** 并排比较。
- 每个结果都记录 **固定的确切模型 ID**、设置、日期和场景包版本。从不使用 `latest` 之类的别名。

## 🚀 快速开始

你需要一台 Debian 13 虚拟机（4 vCPU、8 GB 内存、60 GB 以上磁盘）。第一次用 VMware 或 Debian？请改为按照 **[10 · 一步一步](../docs/10-Step-by-Step/README/README.zh-CN.md)** 操作。

命令要 **一行一行** 地运行：

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab，然后注销并重新登录
./outage lab up garage-labs            # 预期：Health 4/4
./outage play garage-labs --level easy # 工单到达，开始计时
./outage check                         # 还有哪些是红的？
./outage shell pc1                     # 调查并修复
./outage report                        # 事后复盘
```

让免费的本地 AI 解决同样的故障：

```bash
./outage model list                    # Ollama 模型会自动出现
./outage bench --pick                  # 勾选最多 10 个模型
./outage web --host 0.0.0.0            # 或者全部在浏览器中完成
```

## 🏆 提交到排行榜

1. `./outage submit` 把已完成的游戏（你的和你的模型的）打包成一段文本。在此之前什么都不会离开你的电脑。
2. 把它粘贴到 **📊 Result submission** Issue 表单中。
3. 机器人重新检查分数、记录的命令和场景包，拒绝密钥或隐私数据，并创建拉取请求。
4. 合并后，结果连同回放出现在 **[排行榜](https://jongwooish.github.io/OUTAGE-Bench/)** 上。

| 徽章 | 含义 |
|---|---|
| ✅ 官方 | 由官方自动化运行 |
| 🔁 已复现 | 社区结果经官方重跑，结果相近 |
| 🟡 社区 | 通过了自动检查 |
| 📐 参考 | 场景设计者本人的游戏（不参与排名） |

## 📚 文档

| 文档 | 内容 |
|---|---|
| [01 · 入门](../docs/01-Get-Started/README/README.zh-CN.md) | 需要什么，现在能做什么 |
| [02 · 使用方法](../docs/02-How-to-Use/README/README.zh-CN.md) | 所有 `outage` 命令和计分规则 |
| [03 · 场景指南](../docs/03-Scenario-Guide/README/README.zh-CN.md) | 公司、场景和难度 |
| [04 · 概念](../docs/04-Concepts/README/README.zh-CN.md) | 项目背后的想法 |
| [05 · 架构](../docs/05-Architecture/README/README.zh-CN.md) | 引擎、检查器和基准测试如何配合 |
| [06 · Configuration](../docs/06-Configuration/README/README.zh-CN.md) | 简短的安装参考 |
| [07 · 基准测试](../docs/07-Bench/README/README.zh-CN.md) | AI 模型、四个工具、MCP、提交、联赛 |
| [08 · 故障排除](../docs/08-Troubleshooting/README/README.zh-CN.md) | 开发过程中真实遇到的问题 |
| [09 · 参考](../docs/09-Reference/README/README.zh-CN.md) | 文件、格式和设置 |
| [10 · 一步一步](../docs/10-Step-by-Step/README/README.zh-CN.md) | **从空电脑到排行榜，用 VMware 慢慢来** |
| [11 · 浏览器和 Windows](../docs/11-Browser-and-Windows/README/README.zh-CN.md) | **GitHub Codespaces、Windows 应用和官方运行** |
| [更新日志](../CHANGELOG/README/README.zh-CN.md) | 有哪些变化 |

## 🗂 项目结构

```text
OUTAGE-Bench/
├── outage            ← 你运行的命令
├── engine/           ← 游戏引擎：实验、场景、计时、检查器、计分、记录器、事后复盘、结果
├── bench/            ← AI 基准测试：四个工具、智能体循环、提供方、模型向导、MCP 服务器、网页界面
├── companies/        ← 虚拟公司 (containerlab 拓扑和配置)
├── data/
│   ├── scenarios/    ← 一个故障一个 TOML 文件
│   └── results/      ← 已接受的排行榜结果 (官方、社区、人类)
├── site/             ← 排行榜和回放页面 (GitHub Pages)
├── lab/              ← 主机安装、冒烟测试、第一个练习故障
├── windows/              ← Windows 应用（PowerShell 启动器，发布时构建为 .exe）
├── .devcontainer/        ← 浏览器版（GitHub Codespaces）
├── examples/         ← 如何编写自己的场景
├── tools/            ← 检查器和构建器：文档、场景、隐私、结果、网站
├── tests/            ← 单元测试 (仅标准库)
├── docs/             ← 6 种语言的文档
├── CHANGELOG/        ← 6 种语言的更新日志
└── .github/          ← Issue 表单、Issue 指南、CI、提交机器人、Pages
```

## 🗺 路线图

| 阶段 | 内容 | 状态 |
|---|---|---|
| M0 | 仓库骨架、实验基础 | ✅ 完成 |
| M1 | 实验引擎 + Garage Labs + 面向人的 CLI | ✅ 完成 |
| M2 | 场景格式、种子、计分、事后复盘 + 5 个场景 | ✅ 完成 |
| M3 | AI 连接 (MCP)、设置向导、本地 AI 检测、最多选 10 个 | ✅ 完成 |
| M4 | 网页界面、结果提交、排行榜、回放查看器 | ✅ 完成 |
| M5 | 其余 3 家公司 + 15 个场景 + 真实告警 | ✅ 完成 |
| M6 | 新模型自动化、浏览器版和 Windows 版、首次官方运行 → **v0.1 发布** | ✅ 完成 |

版本 **只通过 GitHub Releases** 区分（没有版本文件夹）：`v0.1` 首个版本 · `v0.1.x` 小修复 · `v0.2`、`v0.3` … 模型变化（**自动**）或较大改动。

## 🛡 安全

AI 参赛者 **只在隔离的虚拟公司内** 运行命令。实验环境与主机和互联网隔离，命令的范围、时间和次数都有限制。API 密钥只保存在你的机器上，绝不会写入结果。

## 📝 如何写 Issue

发现了 bug、有场景想法，或者想测试某个模型？请提交 Issue——6 种语言都可以。

**1. 先搜索。** 查看 [已有的 Issue](https://github.com/jongwooish/OUTAGE-Bench/issues) 和 [08 故障排除](../docs/08-Troubleshooting/README/README.zh-CN.md)。

**2. 选择合适的表单。** 打开 **Issues → New issue**，选择一个：

| 表单 | 什么时候用 |
|---|---|
| 🐞 Bug report | 按文档操作却不工作 |
| 🧩 Scenario idea | 想建议一个故障场景 |
| 🤖 Model test request | 想测试某个模型，但自己跑不了 |
| 📊 Result submission | 想把基准测试结果放上排行榜 |
| 🧑‍💻 Human record | 想把自己的记录放进人类联赛 |

**3. 写清楚标题。** `[范围] 发生了什么` —— 例如 `[lab/02-smoke-test] verify.sh 显示 OSPF 不是 Full`。

**4. 写出复现所需的信息**（bug）：
- 你运行的命令和 **完整** 的错误信息（复制文本，不要只截图）
- 你原本期望的结果
- 你的环境：

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. 有帮助就附上截图。** 先把个人信息模糊处理。**6. 一个 Issue 一个问题。**

> ⚠️ **绝不要粘贴** API 密钥、密码、令牌或你自己网络的真实 IP。`10.0.12.1` 这样的实验地址没问题。
> 安全问题请不要公开提 Issue——参见 [SECURITY.md](../.github/SECURITY.md)。

更多：[Issue 指南](../.github/issue-guide/README/README.zh-CN.md)

## 🤝 参与贡献

- **场景想法** —— 使用 🧩 *Scenario idea* 表单，或参考 [`examples/custom-scenario`](../examples/custom-scenario) 自己编写，再用 `python3 tools/check_scenarios.py` 检查。
- **翻译** —— 所有文档都有 6 种语言，欢迎修正。
- **代码** —— 只用 Python 标准库。提交拉取请求前请运行 `python3 -m unittest`、`python3 tools/check_docs.py` 和 `python3 tools/privacy_check.py`。参见 [CONTRIBUTING.md](../.github/CONTRIBUTING.md)。

## 📑 引用

如果你在论文或报告中使用 OUTAGE-Bench：

```bibtex
@software{outage_bench,
  author = {Yun, Jongwoo},
  title  = {OUTAGE-Bench: an infrastructure outage simulator and AI benchmark},
  year   = {2026},
  url    = {https://github.com/jongwooish/OUTAGE-Bench}
}
```

## 📄 许可证与作者

- 代码和文档：[MIT License](../LICENSE) © 2026 Jongwoo Yun。
- 基于 [containerlab](https://containerlab.dev)、[FRR](https://frrouting.org)、nginx、BIND9 和 PostgreSQL 构建，它们各自遵循自己的许可证。

**Jongwoo Yun** — [@jongwooish](https://github.com/jongwooish) · 场景设计者：2026 年韩国京畿道技能大赛 IT 网络系统项目金牌得主。
其他项目：[Kubernetes: ONCE UPON AN ESCAPE](https://github.com/jongwooish/Kubernetes-ONCE-UPON-AN-ESCAPE)、[SteamOS-Unattended](https://github.com/jongwooish/SteamOS-Unattended)、[Claude-Squeeze](https://github.com/jongwooish/Claude-Squeeze)。
