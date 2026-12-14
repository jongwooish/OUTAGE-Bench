[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 10 · 一步一步：从空电脑到排行榜

本指南走得很慢，假设你从没用过 VMware 或 Debian。
请按顺序完成每个部分。每个部分最后都有 **✅ 检查**——检查通过之前不要继续。

| 部分 | 做什么 | 时间 |
|---|---|---|
| [1](#第-1-部分--你需要什么) | 检查你的电脑 | 5 分钟 |
| [2](#第-2-部分--安装-vmware-workstation) | 安装 VMware Workstation | 10 分钟 |
| [3](#第-3-部分--创建虚拟机) | 创建虚拟机 | 10 分钟 |
| [4](#第-4-部分--安装-debian-13) | 安装 Debian 13 | 20 分钟 |
| [5](#第-5-部分--从电脑用-ssh-连接) | 从电脑用 SSH 连接 | 5 分钟 |
| [6](#第-6-部分--安装-outage-bench) | 安装 OUTAGE-Bench | 15 分钟 |
| [7](#第-7-部分--解决第一个故障) | 解决第一个故障 | 15 分钟 |
| [8](#第-8-部分--网页界面) | 在电脑浏览器中使用网页界面 | 5 分钟 |
| [9](#第-9-部分--让免费的本地-ai-来解) | 让免费的本地 AI 来解 | 20 分钟 |
| [10](#第-10-部分--把结果发送到排行榜) | 把结果发送到排行榜 | 5 分钟 |
| [11](#第-11-部分--停止保存再回来) | 停止、保存、再回来 | 2 分钟 |

> **黄金规则：** 命令要 **一行一行** 地粘贴并运行，等每条命令结束（重新看到提示符 `$` 或 `#`）再继续。一次粘贴整段可能会丢行。

---

## 第 1 部分 · 你需要什么

**工作原理。** OUTAGE-Bench 用容器搭建一个小型 *虚拟公司*（路由器、交换机、Web 服务器、DNS、数据库），故意弄坏某个地方，然后让你或 AI 来修复。这一切都运行在你电脑上的 **一台 Linux 虚拟机（VM）** 中，所以不会碰到你真实的电脑。

```
 你的电脑 (Windows)
 └── VMware Workstation
     └── VM: Debian 13           ← 一切都在这里发生
         ├── Docker + containerlab
         └── 虚拟公司: pc1 · gw · sw · web · dns · db
```

| 项目 | 最低 | 推荐 |
|---|---|---|
| 电脑内存 (RAM) | 16 GB | 32 GB |
| 可用磁盘 | 80 GB | 150 GB |
| CPU | 支持虚拟化的 4 核 (Intel VT-x / AMD-V) | 8 核 |
| 网络 | 安装期间需要 | |

**虚拟化开启了吗？** 在 Windows 中打开 **任务管理器 → 性能 → CPU**，查看 **虚拟化：已启用**。如果显示 *已禁用*，请在电脑的 BIOS/UEFI 中开启 *Intel VT-x* 或 *SVM (AMD-V)*。

✅ **检查：** 任务管理器显示 *虚拟化：已启用*。

---

## 第 2 部分 · 安装 VMware Workstation

1. 从 Broadcom 网站下载 Windows 版 **VMware Workstation Pro**。个人使用免费，下载需要一个免费的 Broadcom 账号。
2. 运行安装程序，保留默认选项。如果要求重启就重启。
3. 等待时顺便下载 Debian 安装镜像：打开 **https://www.debian.org/download**，下载 **amd64 的 netinst ISO**（`debian-13.x.x-amd64-netinst.iso`，约 700 MB）。

✅ **检查：** VMware Workstation 能打开，*下载* 文件夹里有 `.iso` 文件。

---

## 第 3 部分 · 创建虚拟机

在 VMware Workstation 中点击 **File → New Virtual Machine…**，按下表回答向导：

| 向导页面 | 选择 |
|---|---|
| Type of configuration | **Typical** |
| Install from | **Installer disc image file (iso)** → *Browse…* → Debian 的 `.iso` |
| Guest operating system | **Linux**，版本 **Debian 12.x 64-bit**（或列表中最新的 *Debian*——这只是个标签） |
| Virtual machine name | `OUTAGE-Bench` |
| Disk size | **80 GB**，*Store virtual disk as a single file* |

在最后一页点 *Finish* 之前，先点 **Customize Hardware…**：

| 硬件 | 设置为 |
|---|---|
| Memory | **8192 MB**（8 GB）。如果要做第 9 部分（本地 AI），用 **12–16 GB** |
| Processors | 总共 **4** 核（例如 1 个处理器 × 4 核） |
| Processors → *Virtualize Intel VT-x/EPT or AMD-V/RVI* | ✔ 开启（现在用不到，为以后准备） |
| Network Adapter | **NAT** |
| Sound card, Printer | 可以删除 |

点击 **Close → Finish**。如果 VMware 提示 *Easy Install*，Debian 不会用到它，没关系。

**看到这样就对了：** 示例虚拟机：内存 8 GB、4 个处理器、NAT。这台测试虚拟机的磁盘是 20 GB；80 GB 能容下所有公司。

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

✅ **检查：** 左侧库中出现 `OUTAGE-Bench` 虚拟机：内存 8 GB、4 个处理器、80 GB 磁盘、NAT。

---

## 第 4 部分 · 安装 Debian 13

点击 **Power on this virtual machine**。在虚拟机窗口内点击即可输入；按 **Ctrl + Alt** 取回鼠标。

按下表完成安装程序（方向键移动，**空格** 勾选，**回车** 继续）：

| 安装页面 | 回答 |
|---|---|
| 启动菜单 | **Graphical install** |
| 语言 / 地区 / 键盘 | 按自己的选择 |
| Hostname | `outage`（任何名字都行） |
| Domain name | **留空** |
| Root password | **留空** → 你的用户会自动获得 `sudo` |
| Full name / Username | 例如 `player`——记住它 |
| Password | 设一个并记住 |
| Partitioning | **Guided – use entire disk** → 唯一的磁盘 → **All files in one partition** → **Finish partitioning** → **Yes** |
| 软件包管理器 | 选你所在国家的镜像 → `deb.debian.org` 即可 → 代理 **留空** |
| Popularity contest | **No** |
| Software selection | ☐ *Debian desktop environment*（取消，不需要） · ☑ **SSH server** · ☑ **standard system utilities** |
| 安装 GRUB | **Yes** → `/dev/sda` |
| Installation complete | **Continue**——虚拟机会重启 |

重启后会看到文字登录界面。输入用户名和密码（输入密码时不会显示，这是正常的）。

查看虚拟机的 IP 地址并记下来：

```bash
ip -br a
```

看不是 `lo` 的那一行，例如 `ens33  UP  192.168.126.135/24`。`/24` 前面的部分就是 IP（这里是 `192.168.126.135`）。

**看到这样就对了：**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

✅ **检查：** `sudo whoami` 输出 `root`，并且你已记下虚拟机的 IP。

---

## 第 5 部分 · 从电脑用 SSH 连接

在 VMware 窗口里输入也可以，但在电脑自己的终端里复制粘贴要方便得多。

1. 在 Windows 上打开 **终端**（或 PowerShell）。
2. 连接（使用第 4 部分的用户名和 IP）：

```bash
ssh player@192.168.126.135
```

3. 第一次会问 `Are you sure you want to continue connecting?` → 输入 `yes`，然后输入密码。

从现在起，**本指南的所有命令都在这个 SSH 窗口中（也就是虚拟机内）运行**。

> 💡 **现在拍一个快照。** 在 VMware 中：**VM → Snapshot → Take Snapshot…**，命名为 `clean Debian`。以后如果出了大问题，几秒钟就能回到这里。

✅ **检查：** 终端提示符类似 `player@outage:~$`。

---

## 第 6 部分 · 安装 OUTAGE-Bench

**6-1 · 下载项目**

```bash
sudo apt-get install -y git
```

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
```

```bash
cd OUTAGE-Bench
```

**6-2 · 安装 Docker 和 containerlab**（一个脚本全部搞定，需要几分钟）

```bash
bash lab/01-host-setup/setup-host.sh
```

它会安装基础工具、Docker Engine（来自已签名的 Docker 官方仓库）、containerlab，把你加入 `docker` 组，最后打印版本汇总。

**6-3 · 注销并重新登录**——这样新的 `docker` 组才会生效。

```bash
exit
```

```bash
ssh player@192.168.126.135
```

```bash
cd OUTAGE-Bench
```

**6-4 · 用两台虚拟路由器测试实验环境**

```bash
docker run --rm hello-world
```

```bash
bash lab/02-smoke-test/deploy.sh
```

```bash
bash lab/02-smoke-test/verify.sh
```

```bash
bash lab/02-smoke-test/destroy.sh
```

**6-5 · 搭建第一家虚拟公司 Garage Labs**（第一次会下载 4 个镜像，需要几分钟）

```bash
./outage lab up garage-labs
```

```
[pc1] ── [gw] ── [sw] ──┬── [web]  nginx
 办公室   路由器  交换机  ├── [dns]  BIND9
                         └── [db]   PostgreSQL
```

**看到这样就对了：**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

✅ **检查：** `hello-world` 输出 *Hello from Docker!*，`verify.sh` 显示 **PASS 6 / FAIL 0**，`lab up` 以 **Health: 4/4** 结束。

> 💡 再拍一个快照：`OUTAGE-Bench installed`。

---

## 第 7 部分 · 解决第一个故障

**7-1 · 开始游戏。** 它会重置公司、弄坏某个地方，并给你一张工单。**计时从现在开始。**

```bash
./outage play garage-labs --level easy
```

仔细阅读工单——上面只写用户看到的现象，从不写原因。

**7-2 · 问检查器哪些是红的。**

```bash
./outage check
```

它会列出健康检查以及失败的项目。全部变绿就赢了。

**7-3 · 调查。** 在节点上打开 shell。节点有 `pc1`、`gw`、`sw`、`web`、`dns`、`db`。

```bash
./outage shell pc1
```

你现在就在这个节点 *里面* 了。用常见的 Linux 工具追踪问题，例如 `ip a`、`ip route`、`ping`、`dig`、`curl`。输入 `exit` 回到虚拟机，然后打开下一个可疑的节点。

> 像值班工程师一样工作：从用户看到的地方（`pc1`）开始，沿着路径一步一步走（路由器 → 交换机 → 服务器）。通过 `shell` 或 `run` 运行的每条命令都会记录到事后复盘中。

**7-4 · 修复。** 在找到原因的节点上修好它，然后再检查一次：

```bash
./outage check
```

出现 **RECOVERED!** 时计时停止，显示你的分数和等级。

**卡住了？**

| 命令 | 作用 | 代价 |
|---|---|---|
| `./outage hint` | 显示下一条提示 | 每条 −150 分 |
| `./outage giveup` | 结束游戏并显示原因 | 等级 F |
| `./outage status` | 显示当前游戏和时间 | 免费 |

**7-5 · 阅读事后复盘**——原因、修复、时间线和预防：

```bash
./outage report
```

**计分方式：** 从 1000 分开始。easy 有 5 分钟免费时间（normal 10 分钟，hard 15 分钟）；之后每 2 秒扣 1 分。提示扣 150 分，危险命令（例如盲目删除）扣 100 分。等级：S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D 更低。

接下来试试 `--level normal` 和 `--level hard`。`./outage list` 列出所有场景，`--seed 42` 可以重玩完全相同的一局。

**看到这样就对了：**

![a ticket arrives](../../assets/screenshots/m1-02-02-e1-ticket.png)

<details>
<summary><b>剧透:</b> 用截图跟完整一局 (Garage Labs h1)</summary>

工单到达。

![工单到达。](../../assets/screenshots/m1-02-08-h1-ticket.png)

`./outage check`：5 项中通过 3 项。

![/outage check`：5 项中通过 3 项。](../../assets/screenshots/m1-02-09-h1-check-3of5.png)

修好一个故障：4/5。

![修好一个故障：4/5。](../../assets/screenshots/m1-02-10-h1-mtu-fixed.png)

修好第二个仍是 4/5——还有第三个。

![修好第二个仍是 4/5——还有第三个。](../../assets/screenshots/m1-02-11-h1-dns-fixed.png)

全部修好：RECOVERED，显示时间和分数。

![全部修好：RECOVERED，显示时间和分数。](../../assets/screenshots/m1-02-12-h1-recovered.png)

事后复盘和 `lab down`。

![事后复盘和 `lab down`。](../../assets/screenshots/m1-02-13-h1-report-lab-down.png)

</details>

✅ **检查：** 你看到了 **RECOVERED!**（或放弃了），并且 `./outage report` 显示了事后复盘。

---

## 第 8 部分 · 网页界面

上面的所有操作也可以在电脑的浏览器中完成。

```bash
./outage web --host 0.0.0.0
```

它会打印类似这样的地址：

```
OUTAGE-Bench web is running. Open:

  http://192.168.126.135:8765/?token=K7Q2M9XW4P
```

1. 把包括 `?token=…` 在内的 **完整地址** 复制到电脑浏览器（Chrome、Edge 等）中。
2. 令牌就是这个界面的密码。请准确输入；每次启动 `web` 都会改变。
3. 使用期间保持 SSH 窗口打开。在其中按 **Ctrl + C** 即可关闭网页界面。

网页界面可以查看你的模型、启动 AI 运行、列出结果，并生成提交到排行榜的内容。

**看到这样就对了：**

![the web screen in a browser](../../assets/screenshots/m4-01-01-web-screen.png)

✅ **检查：** 电脑浏览器中打开了 OUTAGE-Bench 页面。

---

## 第 9 部分 · 让免费的本地 AI 来解

不需要付费 API 密钥。**Ollama** 在虚拟机里免费运行一个小模型。它比云端模型慢，但不花钱。

> 先给虚拟机加内存：关机（`sudo poweroff`），在 *VM Settings* 中把 **Memory 设为 12–16 GB**，再开机。

**9-1 · 安装 Ollama 并下载一个小模型**（约 2.5 GB）

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

```bash
ollama pull qwen3:4b
```

**9-2 · 确认 OUTAGE-Bench 能看到它。** 本地模型会被自动发现——不需要密钥，也不需要向导。

```bash
./outage model list
```

应该能看到 `qwen3:4b (Ollama)` 标记为 ready。

**9-3 · 让它解一个场景**

```bash
./outage bench --model qwen3:4b --scenario e1 --seeds 1
```

它会显示将运行多少次，并询问 `Start? [y/N]` → 输入 `y`。

也可以用 `./outage bench --pick` 从列表中选择，或在网页界面中点 **Run**。

AI 拿到同样的工单，只有四个工具：读工单、读告警、在节点上运行一条命令、提交报告。它和你遵守同样的规则、同样的计分。一次运行在 60 次工具调用或 30 分钟后停止。

> 付费或免费的云端模型（Anthropic、OpenAI、Gemini、GitHub Models、Groq、OpenRouter 等）用 `./outage model add` 添加。密钥只保存在你的机器上。参见 [07 基准测试](../../07-Bench/README/README.zh-CN.md)。

**看到这样就对了：**

![model list with an Ollama model ready](../../assets/screenshots/m3-01-01-model-list-ollama-ready.png)

✅ **检查：** 运行以一行结果结束（是否恢复、时间、分数）。

---

## 第 10 部分 · 把结果发送到排行榜

每一局结束的游戏——你的和你的模型的——都保存在虚拟机里。**在你决定之前什么都不会发送。**

1. 生成提交文本：

```bash
./outage submit
```

（`./outage submit --list` 可以先查看将发送什么；网页界面上有 **Make a submission** 按钮。）

2. 复制它打印的全部文本。
3. 在 GitHub 上打开仓库 → **Issues → New issue → 📊 Result submission**，把文本粘贴到表单中并提交。
4. 机器人会再次检查所有内容（分数、记录的命令、没有密钥或隐私数据）并创建拉取请求。维护者合并后，你的结果会连同每条命令的回放出现在 **[排行榜](https://jongwooish.github.io/OUTAGE-Bench/)** 上。

**看到这样就对了：**

![the bot comment and the pull request](../../assets/screenshots/m4-01-02-bot-comment-and-pr.png)

✅ **检查：** 机器人在你的 Issue 中评论说结果通过了检查。

---

## 第 11 部分 · 停止、保存、再回来

**今天到此为止：**

```bash
./outage lab down
```

```bash
sudo poweroff
```

**以后再回来：** 在 VMware 中启动虚拟机，用 SSH 连接（第 5 部分），然后：

```bash
cd OUTAGE-Bench
```

```bash
git pull
```

```bash
./outage lab up garage-labs
```

`git pull` 会获取最新的场景和修复。

---

## 出问题时

| 你看到 | 怎么做 |
|---|---|
| `permission denied ... docker.sock` | 安装后没有注销再登录（6-3）。现在去做。 |
| `ssh: connect ... timed out` | 虚拟机关了或 IP 变了。在 VMware 窗口中运行 `ip -br a`。 |
| 粘贴后少了几行 | **一行一行** 地粘贴。 |
| 电脑上打不开网页 | 是用 `--host 0.0.0.0` 启动的吗？IP 是虚拟机的吗？完整的 `?token=…` 部分都在吗？ |
| `Health` 不是 4/4 | 运行 `./outage lab reset`。 |
| 磁盘满了 | 用 `df -h` 查看；`docker system prune` 可清理旧镜像。 |
| 其他问题 | 回到快照，或查看 [08 故障排除](../../08-Troubleshooting/README/README.zh-CN.md)。 |

更多：[02 使用方法](../../02-How-to-Use/README/README.zh-CN.md)（所有命令）· [07 基准测试](../../07-Bench/README/README.zh-CN.md)（AI 模型）
