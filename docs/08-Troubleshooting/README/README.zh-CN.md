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

仍然解决不了？请提交 🐞 Bug report：[Issue 指南](../../../.github/issue-guide/README/README.zh-CN.md)
