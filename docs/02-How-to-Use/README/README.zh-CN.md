[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 02 · 使用方法

> 🚧 标为 *计划中* 的命令会在 v0.1 开发期间加入。所有命令都请在仓库目录(`~/OUTAGE-Bench`)中 **逐行** 执行。

## 现在可用 — `outage` 命令

| 命令 | 作用 |
|---|---|
| `./outage list` | 列出公司和场景 (只显示工单，不显示原因) |
| `./outage lab up [company]` | 搭建虚拟公司并等待其恢复正常 |
| `./outage lab down` · `lab reset` · `lab status` | 删除 · 干净地重建 · 查看状态 |
| `./outage play <company> --level easy\|normal\|hard` | 重置公司，注入该难度的故障并显示工单 |
| `./outage play <company> --scenario e1 --seed 42` | 玩指定的一个场景；相同种子得到相同的游戏 |
| `./outage check` | 询问判分器是否已恢复 (显示仍为红色的检查项) |
| `./outage hint` | 查看下一条提示 (每条 −150 分) |
| `./outage giveup` | 结束游戏并查看根本原因 |
| `./outage report` | 查看最近一次结束的游戏的事后复盘 |
| `./outage shell <node>` | 在节点上打开 shell (pc1, gw, sw, web, dns, db) |
| `./outage run <node> <命令>` | 在节点上运行一条命令 (会被记录) |
| `./outage status` | 查看当前游戏 |
| `./outage model add` · `model list` · `model remove --name <名称>` | 用向导添加 AI 模型(无需编程)、列出、删除 |
| `./outage bench --pick` | 最多选 10 个模型来玩 |
| `./outage bench --model <名称> --scenario e1 --seeds 1,2,3` | 用指定的模型、场景和种子运行 |
| `./outage mcp` | 通过 MCP 为外部代理提供四个工具 |
| `./outage web` | Web 界面：模型、运行、结果、提交 (要在运行虚拟机的电脑上打开，用 `--host 0.0.0.0`) |
| `./outage submit` | 把完成的游戏打包提交到排行榜 (先用 `--list` 查看) |

### 计分

| 规则 | 值 |
|---|---|
| 起始 | 1000 分 |
| 免扣分时间 | 🟢 easy 5 分钟 · 🟡 normal 10 分钟 · 🔴 hard 15 分钟 |
| 超过之后 | 每 2 秒 −1 分 |
| 每条提示 | −150 分 |
| 每条危险命令 | −100 分 |
| 等级 | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D 更低 · F 放弃 |

如果游戏中重建了实验环境(`lab up` / `lab reset`)，本局无效。

通过 `./outage shell` 或 `./outage run` 执行的命令会记录在事后复盘的时间线中。每局游戏的地址段和域名由种子决定；用 `--seed` 可以重玩同一局。

## 游戏画面

工单到达，`./outage check` 显示仍然是红色的检查：

![游戏画面](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

所有检查都变绿时——时间、提示和分数：

![RECOVERED](../../assets/screenshots/m1-01-07-recovered-score.png)

## 实验环境基础 (v0.0)

| 命令 | 作用 |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | 安装 Docker 和 containerlab |
| `bash lab/02-smoke-test/deploy.sh` | 启动两台虚拟路由器 |
| `bash lab/02-smoke-test/verify.sh` | 检查实验环境 (预期 PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | 删除实验环境 |
| `bash lab/03-first-outage/break.sh` | 开始练习故障 |
| `bash lab/03-first-outage/check.sh` | 检查修复结果并显示用时 |

## 计划中 (v0.1)

| 命令 | 作用 |
|---|---|
| `outage play --random` | 随机出动：不知道是哪家公司、什么故障 |
