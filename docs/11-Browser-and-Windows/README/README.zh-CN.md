[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 11 · 浏览器版和 Windows 版

OUTAGE-Bench 会弄坏真实的 Linux 服务器，所以总要有一台 Linux 在某处运行。这两个版本把它放在对你最方便的地方：

| 版本 | Linux 在哪里运行 | 需要 | 适合 |
|---|---|---|---|
| 🌐 **浏览器** (GitHub Codespaces) | GitHub 的云端机器 | GitHub 账号和浏览器 | 在任何电脑上 5 分钟试玩 |
| 🪟 **Windows 应用** | 你电脑上的 WSL 2 | Windows 10/11、开启虚拟化、首次需要管理员权限 | 在自己电脑上离线玩 |
| 🖥 VMware（传统方式） | 你电脑上的虚拟机 | 参见 [10 · 一步一步](../../10-Step-by-Step/README/README.zh-CN.md) | 完全掌控、快照 |

各版本的游戏、计分和排行榜都相同。

---

## 🌐 浏览器版 (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1)

1. 点击上面的按钮（README 中也有）并登录 GitHub。
2. 保持推荐的机器（4 核），点击 **Create codespace**。首次启动需要几分钟，浏览器中会打开 VS Code。
3. 下方终端会显示简短说明。请一行一行运行：

```bash
./outage lab up garage-labs
```

```bash
./outage play garage-labs --level easy
```

4. **网页界面：** 运行 `./outage web --host 0.0.0.0`，打开 **PORTS** 标签页，点击端口 **8765** 旁的地球图标，并在地址后加上终端中显示的 `?token=...`。

**费用。** Codespaces 计入的是*你自己*的 GitHub 账号，而不是本项目。个人账号每月有免费的核心时长和存储；用完后，除非你设置了消费上限，否则只会暂停到下个月。休息时请停止 codespace（*Codespaces → … → Stop*）——4 核机器每小时消耗 4 核心小时。

**限制。** Codespaces 不支持嵌套虚拟化，OUTAGE-Bench 也不需要。如果使用 VLAN 的公司（Nightshift Corp.、Maple High）在 codespace 中无法健康启动，可能是云端机器的内核缺少模块——这些公司请用 Windows 应用或 VMware。

---

## 🪟 Windows 应用

这个应用是一个小型启动器。它准备好 WSL 2（Windows 里的 Linux），在其中安装 Debian、Docker 和 containerlab，然后在浏览器中打开网页界面。再次运行时只做还缺少的部分。

1. 从最新的 [Release](https://github.com/jongwooish/OUTAGE-Bench/releases) 下载 **OUTAGE-Bench.exe**。（更喜欢脚本？也附带了 `OUTAGE-Bench.ps1`，代码相同。）
2. 用同一版本的 `SHA256SUMS.txt` 校验下载（PowerShell：`Get-FileHash .\OUTAGE-Bench.exe`）。
3. **仅第一次：** 右键 → **以管理员身份运行**。如果没有 WSL，会自动安装并要求重启 Windows。重启后再次启动应用（之后普通双击即可）。
4. 等待 Debian、Docker 和 containerlab 安装完成（首次 5–10 分钟）。
5. 浏览器会打开 `http://localhost:8765/?token=...`，即网页界面。玩的时候保持应用窗口打开，关闭即停止。

**Windows SmartScreen** 可能会警告，因为应用没有代码签名。只有在校验和与版本一致时，才点击 *更多信息 → 仍要运行*。

**用命令行代替网页界面：**

```powershell
.\OUTAGE-Bench.exe -Shell
```

会在 OUTAGE-Bench 目录打开一个 Linux shell，其他指南中的所有 `./outage` 命令都能用。

**开始之前：**

| 检查 | 方法 |
|---|---|
| 虚拟化已开启 | 任务管理器 → 性能 → CPU → *虚拟化：已启用* |
| 内存 | 建议 16 GB 内存（WSL 按实验环境需要占用） |
| 磁盘 | 约 20 GB 可用空间 |

**出问题时**

| 你看到 | 怎么做 |
|---|---|
| "WSL is not installed yet ... Run as administrator" | 以管理员身份运行一次应用，然后重启 Windows。 |
| "Could not install Debian" | 在 BIOS/UEFI 中开启虚拟化，重启后重试。 |
| A step failed inside Linux | 运行 `OUTAGE-Bench.exe -Shell` 查看信息；Linux 端问题见 [08 故障排除](../../08-Troubleshooting/README/README.zh-CN.md)。 |
| 浏览器什么都没显示 | 再等几秒后刷新；地址必须包含 `?token=`。 |

---

## ✅ 官方运行（维护者）

**official-bench** 工作流（Actions 标签 → *official-bench* → *Run workflow*）让 AI 模型在 GitHub 托管的运行器上解题，并打开一个把结果放进 `data/results/official/` 的拉取请求（排行榜上显示 ✅）。

- 免费模型：通过工作流自己的令牌使用 GitHub Models。列表在 [`bench/official.toml`](../../../bench/official.toml) 中，运行时会与实时目录核对。
- [`bench/roster.toml`](../../../bench/roster.toml) 中的付费模型只有在其密钥设置为 Actions secret 时才会参加（`ANTHROPIC_API_KEY`、`OPENAI_API_KEY` 等）。密钥绝不会进入仓库。
- 每月自动用免费模型跑一次 Garage Labs。每次运行的对话记录保留 30 天。

更多：[07 基准测试](../../07-Bench/README/README.zh-CN.md) · [10 · 一步一步](../../10-Step-by-Step/README/README.zh-CN.md)
