[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 08 · 故障排除

这里收集了构建 OUTAGE-Bench 过程中发现的问题。随着项目推进，会补充截图。

| 现象 | 需要检查的内容 |
|---|---|
| `Could not read the Docker repository` | Docker 官方仓库是否为你的架构提供 Debian 13 (trixie) 的软件包。运行 `sudo apt-get update` 并阅读完整的错误信息。 |
| 启动 `setup-host.sh` 后立刻出现红色 `[x]` 行，文字变成乱码 (`♦`) | 旧版软件包拒绝以 `root` 运行，而文本控制台无法显示非英文字符。请使用当前的脚本 (可以用 `root` 或 sudo 用户运行，并以英文输出)。 |
| `E: The repository 'cdrom://[Debian GNU/Linux ...]' does not have a Release file.` | Debian 是用 DVD/BD 镜像安装的，`/etc/apt/sources.list` 里残留了 `cdrom:` 软件源。当前的 `setup-host.sh` 会自动关掉它并添加官方镜像。手动修复：把 `deb cdrom:` 那一行注释掉；如果没有联网软件源，就添加类似 `deb http://deb.debian.org/debian trixie main contrib non-free non-free-firmware` 的单行源，然后运行 `apt-get update`。 |
| `E: Malformed entry 1 in sources file /etc/apt/sources.list.d/debian.sources (URI)` | `.sources` 文件在输入或粘贴时出现了错字或行首空格。删除它，改用 `/etc/apt/sources.list` 中的单行 `deb http://...` 格式。建议通过 SSH 粘贴命令，而不是在 VMware 控制台里操作。 |
| 安装 containerlab 时出现 `usermod: user '' does not exist` (以 `root` 运行时) | 无需理会。containerlab 软件包想把执行安装的用户加入 `clab_admins` 组，但以 `root` 运行时没有这样的用户。`root` 照样可以使用 containerlab。 |
| `./outage: No such file or directory` | 请在仓库目录中执行(`cd ~/OUTAGE-Bench`)，并确认已用 `git pull` 获取最新版本。 |
| 0 秒就显示 `RECOVERED`，或修复命令好像在 check 之前执行了 | 你一次粘贴了多行。请逐行执行命令，等上一条结束后再执行下一条。 |
| 启动 nginx 时 `bind() to 0.0.0.0:80 failed (98: Address in use)` | nginx 已经在运行。再次启动前先用 `ps` 确认。 |
| `The lab was rebuilt during the game … does not count` | 游戏中执行了 `lab up` 或 `lab reset`，故障被重置了。请重新开始该场景。 |
| `./outage lab up` 结束时显示 `Health: 3/4` 或更低 | 等一分钟后运行 `./outage check`。如果一直是红色，运行 `./outage lab reset`。 |
| `permission denied ... docker.sock` | 运行 `setup-host.sh` 后没有重新登录。请注销后重新登录，或重启。 |
| 无法拉取 FRR 镜像 | 虚拟机需要能访问互联网 (NAT)。试试 `ping -c 3 1.1.1.1`，再运行 `docker pull quay.io/frrouting/frr:10.4.1` 查看错误。 |
| `containerlab: command not found` | 再次运行 `lab/01-host-setup/setup-host.sh` 并查看摘要。 |
| OSPF 一直到不了 Full | 等待一分钟左右，然后运行 `sudo docker logs clab-outage-smoke-r1`。 |
| 刚部署完 `verify.sh` 就显示 FAIL | OSPF 需要 10–40 秒。请再运行一次 `verify.sh`。 |

## 真实问题截图

### `./outage: No such file or directory`

新版本还没推送到 GitHub，所以 `git pull` 显示 *Already up to date*。推送后再 pull 一次即可。

![./outage: No such file or directory](../../assets/screenshots/m1-01-01-pull-not-pushed.png)

### 0 秒就 `RECOVERED`

一次粘贴了多行，修复命令在第一次检查之前就运行了。请一行一行地运行。

![0 秒就 `RECOVERED](../../assets/screenshots/m1-02-07-recovered-0s-error.png)

### `bind() ... failed (98: Address in use)`

nginx 已经在运行，又启动了一次。

![bind() ... failed (98: Address in use)](../../assets/screenshots/m1-02-03-nginx-address-in-use.png)

## 制作场景时遇到的问题

> ⚠️ 下面的案例包含 Garage Labs 场景的答案。请在玩过之后，或在自己的场景中遇到同样问题时再打开。

<details>
<summary><b>剧透:</b> 正确的修复不起作用：containerlab 默认 MTU 是 9500 (Garage Labs h1)</summary>

已经执行了答案（`ip link set eth2 mtu 1500`），检查仍停在 4/5。containerlab 不指定时会把链路 MTU 设为 **9500**，于是一个 1500 的端口夹在 9500 的端口之间，大帧仍被丢弃。

![stuck at 4/5](../../assets/screenshots/m1-02-05-h1-not-recovered-error.png)

![eth1/3/4 MTU 9500](../../assets/screenshots/m1-02-06-h1-mtu-9500-cause.png)

现在所有拓扑的每条链路都写上 `mtu: 1500`。自己做公司时也请这样做。

</details>

<details>
<summary><b>剧透:</b> 过早恢复：流量经管理网络绕过了实验环境 (Garage Labs n2)</summary>

还没真正修好就显示 RECOVERED。容器还有 containerlab 创建的管理接口（eth0），流量绕过故障路径从那里走了。

![3/4 before the fix](../../assets/screenshots/m2-01-04-n2-check-3of4-error.png)

![recovered too early](../../assets/screenshots/m2-01-05-n2-recovered-too-early-error.png)

![traffic left through eth0](../../assets/screenshots/m2-01-06-n2-curl-via-mgmt-cause.png)

![isolated lab, 4/4](../../assets/screenshots/m2-01-08-lab-up-isolated-4of4.png)

之后真正的修复过程：

![n2-check-2of4](../../assets/screenshots/m2-01-09-n2-check-2of4.png)

![n2-arp-permanent](../../assets/screenshots/m2-01-07-n2-arp-permanent.png)

![n2-arp-fixed-3of4](../../assets/screenshots/m2-01-10-n2-arp-fixed-3of4.png)

![n2-recovered](../../assets/screenshots/m2-01-11-n2-recovered.png)

现在搭建完成后会关闭每个节点的 eth0，节点之间只能通过公司网络通信。最后一张图是隔离后依然健康的实验环境。

</details>

<details>
<summary><b>剧透:</b> 改了文件，检查却还是红的 (Garage Labs e2)</summary>

配置文件改好了，但什么都没变。服务只在启动或重新加载时读取文件，在那之前改文件没有效果。

![3/5 at the start](../../assets/screenshots/m2-01-01-e2-check-3of5.png)

![file edited, still 3/5](../../assets/screenshots/m2-01-02-e2-file-only-still-3of5.png)

![recovered after the reload](../../assets/screenshots/m2-01-03-e2-recovered.png)

Garage Labs n1 中同样的教训，以及记录器写的事后复盘：

![n1: rndc reload, recovered](../../assets/screenshots/m1-02-04-n1-verified.png)

![postmortem](../../assets/screenshots/m2-02-01-e2-seed7-report-recorder.png)

改完配置后要重新加载或重启服务（`rndc reload`、`nginx -s reload`、`maple-dhcpd restart` 等），再运行 `./outage check`。

</details>

<details>
<summary><b>剧透:</b> 上面两个问题的完整截图</summary>

0 秒恢复和 nginx 错误的完整画面，包括执行过的命令。

![0-second recovery, full screen](../../assets/screenshots/m1-02-07-h1-zero-seconds-error.png)

![nginx Address in use, full screen](../../assets/screenshots/m1-02-03-e1-not-broken-error.png)

</details>

仍然解决不了？请提交 🐞 Bug report：[Issue 指南](../../../.github/issue-guide/README/README.zh-CN.md)
