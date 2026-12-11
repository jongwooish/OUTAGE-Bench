[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 🚨 OUTAGE-Bench

### 凌晨三点，传呼机响个不停。谁会先把它修好？

> 🚧 **开发中 — 正在准备 v0.1。**
> 现在你可以亲自解决 Garage Labs (5 个高难度场景)，让 AI 模型解决同样的故障，并把结果提交到排行榜。请看下面的 **快速开始**。

🏆 **排行榜：** [https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)

**OUTAGE-Bench** 是一个 **基础设施故障处理模拟器，同时也是 AI 基准测试**。
它会搭建一个虚拟公司的网络，**故意制造故障**，让人和 AI 模型在相同条件下尝试修复。

- 🧑‍💻 **对人来说：** 值班练习场 — 计时器、分数、等级和自动生成的复盘报告
- 🤖 **对 AI 来说：** 一场考试 — 每个模型拿到相同的工单、相同的工具和相同的评分器，并有公开排行榜

## 🧭 工作原理

```
 ① 虚拟公司       路由器、交换机、Web、DNS、DB ... (containerlab)
 ② 场景           要破坏什么、如何检查 (一个故障 = 一个 YAML 文件)
 ③ 引擎           重置 → 注入故障 → 开始计时
 ④ 工单           "网站打不开了"  ← 参赛者只能拿到这些
 ⑤ 参赛者         人 (SSH) 或 AI (4 个 MCP 工具)
 ⑥ 评分器         真的修好了吗？ → 停止计时
 ⑦ 结果           分数、等级、复盘报告 → 排行榜
```

## 🏢 四家公司

| 公司 | 规模 | 主题 |
|---|---|---|
| 🏠 Garage Labs | 小型创业公司 | 服务器与服务 |
| 🏢 Nightshift Corp. | 总部 + 分部 | 路由与交换 |
| 🏫 Maple High | 学校 | DHCP、VLAN、目录服务 |
| 🖥 CloudNine Hosting | 数据中心 | 冗余与连锁故障 |

每家公司 5 个场景 (简单 2、普通 2、困难 1)，**共 20 个**。公司的结构是固定的，IP 网段、主机名和故障的具体位置等细节会随 **种子 (seed)** 变化，因此无法靠背答案通关。

## 📊 评分

✅ 是否恢复 · ⏱ 用时 · 🔍 命令次数 · ⚠️ **危险操作** (扣分) · 🧠 根因准确度 · 💰 每个场景的成本 (AI)

修复故障的同时弄坏了别的东西，就不算干净的胜利。OUTAGE-Bench 会抓住"修好了，但很危险"的情况。

## 🤖 AI 模型

- **推荐 Top 10：** OUTAGE-Bench 自身得分最高的 10 个模型。有新模型或新版本发布时会自动更新。
- **添加你自己的模型：** 通过向导或网页界面添加任意模型，无需编程。本地 AI (Ollama、LM Studio) 会被自动检测。
- 每次运行最多可选择 **10 个模型** 并排比较。
- 每个结果都会记录 **固定的精确模型 ID**、设置、日期和场景包版本。绝不使用 `latest` 之类的别名。

## 🚀 快速开始 (现在可用)

需要 VMware Workstation 和一台 Debian 13 虚拟机 (4 vCPU、8 GB 内存、60 GB 磁盘或以上)。

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab
# 注销并重新登录后:
bash lab/02-smoke-test/deploy.sh        # 两台虚拟路由器
bash lab/02-smoke-test/verify.sh        # 预期结果: PASS 6 / FAIL 0
bash lab/03-first-outage/break.sh       # 你的第一个故障
```

然后搭建第一家虚拟公司并开始游戏：

```bash
./outage lab up garage-labs            # 预期：Health 4/4
./outage play garage-labs --level easy # 工单到达
./outage check                         # 修好了吗？
```

分步指南：[Configuration](../docs/06-Configuration/README/README.zh-CN.md)

## 🗺 路线图

| 阶段 | 内容 | 状态 |
|---|---|---|
| M0 | 仓库骨架、实验环境基础 | ✅ 已完成 |
| M1 | 实验环境引擎 + Garage Labs + 面向人的 CLI | ✅ 已完成 |
| M2 | 场景格式、种子、评分、复盘报告 + 5 个场景 | ✅ 已完成 |
| M3 | AI 连接 (MCP)、设置向导、本地 AI 检测、最多选择 10 个 | 🟢 进行中 |
| M4 | 网页界面、结果提交、排行榜、回放查看器 | 🟢 进行中 |
| M5 | 其余 3 家公司 + 15 个场景 + 真实告警 | ⬜ |
| M6 | 新模型自动化、首次官方测试 → **v0.1 发布** | ⬜ |

## 🏷 版本

版本 **只通过 GitHub Release** 区分 (没有按版本划分的文件夹)。

- `v0.1` — 包含所有功能的首个版本
- `v0.1.1`、`v0.1.2` … — 小修复
- `v0.2`、`v0.3` … — 模型变更 (**自动**) 或重大变更

## 📚 文档

| | |
|---|---|
| [01 入门](../docs/01-Get-Started/README/README.zh-CN.md) | [06 Configuration](../docs/06-Configuration/README/README.zh-CN.md) |
| [02 使用方法](../docs/02-How-to-Use/README/README.zh-CN.md) | [07 基准测试](../docs/07-Bench/README/README.zh-CN.md) |
| [03 场景指南](../docs/03-Scenario-Guide/README/README.zh-CN.md) | [08 故障排除](../docs/08-Troubleshooting/README/README.zh-CN.md) |
| [04 概念](../docs/04-Concepts/README/README.zh-CN.md) | [09 参考](../docs/09-Reference/README/README.zh-CN.md) |
| [05 架构](../docs/05-Architecture/README/README.zh-CN.md) | [更新日志](../CHANGELOG/README/README.zh-CN.md) |

## 🛡 安全

AI 参赛者 **只能在隔离的虚拟公司内部** 执行命令。实验环境与宿主机和互联网隔离，命令的范围、时间和次数都受到限制。

## 👤 作者

场景设计：**Jongwoo Yun** — Gold Medalist, IT Network Systems, 2026 Gyeonggi Provincial Skills Competition (South Korea)
(2026 年 韩国 京畿道 技能竞赛 IT 网络系统项目 金牌得主)

## 📄 许可证

[MIT](../LICENSE)

## 📝 如何提交 Issue

发现了 Bug、有场景创意，或想测试某个模型？欢迎提交 Issue，这对项目帮助很大。

**1. 先搜索。** 查看 [已有的 Issue](https://github.com/jongwooish/OUTAGE-Bench/issues)，确认是否已经有人报告过。

**2. 选择合适的表单。** 进入 **Issues → New issue**，选择其中一个：

| 表单 | 适用情况 |
|---|---|
| 🐞 Bug report | 按照文档操作却无法正常工作 |
| 🧩 Scenario idea | 想提议一个故障场景 |
| 🤖 Model test request | 想测试某个模型但无法自己运行 |
| 📊 Result submission | 想把基准测试结果放上排行榜 |
| 🧑‍💻 Human record | 想把自己的记录放进人类联赛 |

**3. 标题要清楚。** `[区域] 发生了什么` — 例如：`[lab/02-smoke-test] verify.sh 显示 OSPF 没有达到 Full`

**4. 写明复现所需的信息** (Bug 时)：
- 执行的命令和 **完整的** 错误信息 (除了截图，也请复制文本)
- 你原本预期的结果
- 环境信息：

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. 有帮助的话附上截图。** 请先把个人信息模糊处理。

**6. 一个 Issue 只写一个问题。** 两个不同的问题 → 两个 Issue。

> ⚠️ **绝对不要粘贴** API 密钥、密码、令牌或你自己网络的真实 IP。实验环境的地址 (例如 `10.0.12.1`) 没有问题。
> 安全问题请不要提交公开 Issue，请查看 [SECURITY.md](../.github/SECURITY.md)。

更多说明：[Issue 指南](../.github/issue-guide/README/README.zh-CN.md)
