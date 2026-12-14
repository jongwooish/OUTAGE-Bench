[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 06 · Configuration

从一台空电脑到你的第一个练习故障，一步一步来。

## 第 1 步 · 创建虚拟机

VMware Workstation → **Create a New Virtual Machine**

| 项目 | 值 |
|---|---|
| 安装镜像 | Debian 13 netinst ISO (amd64) |
| CPU | 4 个或以上 |
| 内存 | 8 GB 或以上 (推荐 16 GB) |
| 磁盘 | 60 GB 或以上 |
| 网络 | NAT |

然后打开 **VM Settings → Processors**，启用 **Virtualize Intel VT-x/EPT or AMD-V/RVI**。现在还用不到，但以后的 Windows Server 节点会用到。

**看到这样就对了：**

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

## 第 2 步 · 安装 Debian 13

- **root 密码留空。** 这样第一个创建的用户会自动获得 `sudo` 权限。
  (设置了 root 密码也没关系：实验脚本也可以用 `root` 运行。)
- 推荐使用体积小的 **netinst** 镜像。如果用 DVD/BD 镜像安装，会残留一个 `cdrom:` 软件源，`setup-host.sh` 会自动把它关掉。
- 在 *Software selection* 中选择 **SSH server** 和 **standard system utilities**。桌面环境可选。

安装完成后登录并检查：

```bash
grep -E 'PRETTY_NAME|VERSION_CODENAME' /etc/os-release   # Debian 13 / trixie
sudo whoami                                             # root
ip -br a                                                # 虚拟机的 IP 地址
```

**看到这样就对了：**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

## 第 3 步 · 获取 OUTAGE-Bench

```bash
sudo apt-get install -y git
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
```

> 提示：也可以在自己的电脑上通过 SSH 操作：`ssh <用户>@<虚拟机IP>`

**看到这样就对了：**

![git clone](../../assets/screenshots/m1-00-03-git-clone.png)

## 第 4 步 · 安装 Docker 和 containerlab

```bash
bash lab/01-host-setup/setup-host.sh
```

| 顺序 | 脚本做的事情 |
|---|---|
| 1 | 安装基础工具 (curl、jq、git、tcpdump、dig …) |
| 2 | 从 Docker 官方仓库安装 **Docker Engine** (校验签名) |
| 3 | 把你的用户加入 `docker` 组 |
| 4 | 从 containerlab 官方 apt 仓库安装 **containerlab** |
| 5 | 拉取 FRR 路由器镜像 |
| 6 | 输出版本摘要 |

> containerlab 仓库按照官方安装指南以 `[trusted=yes]` 方式添加，这意味着不校验仓库签名。Docker 仓库会用签名密钥校验。

**注销并重新登录后** 检查：

```bash
docker run --rm hello-world   # 不用 sudo 也能运行就 OK
containerlab version
```

**看到这样就对了：**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

## 第 5 步 · 冒烟测试 (两台路由器，OSPF)

```
   [ r1 ]  lo 1.1.1.1                    [ r2 ]  lo 2.2.2.2
      eth1 10.0.12.1/30 ─────────────── eth1 10.0.12.2/30
                      OSPF area 0
```

```bash
bash lab/02-smoke-test/deploy.sh
bash lab/02-smoke-test/verify.sh
```

| # | 检查项 |
|---|---|
| 1 | 两个容器都在运行 |
| 2 | OSPF 邻居状态为 **Full** |
| 3 | 双方都通过 OSPF 学到了对方的环回地址 |
| 4 | ping 1.1.1.1 → 2.2.2.2 成功 |

预期结果：**PASS 6 / FAIL 0**。这项检查是 OUTAGE-Bench 评分器的缩小版。

进入路由器看看：

```bash
sudo docker exec -it clab-outage-smoke-r1 vtysh
show ip ospf neighbor
show ip route
```

**看到这样就对了：**

![smoke test deploy](../../assets/screenshots/m1-00-05-deploy.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

## 第 6 步 · 你的第一个故障

```bash
bash lab/03-first-outage/break.sh   # 收到工单
# 找到原因并修复
bash lab/03-first-outage/check.sh   # 恢复了吗？用了多久？
```

提示：`lab/03-first-outage/hints.md` · 答案 (恢复之后再看)：`lab/03-first-outage/answer.md`

从干净状态重新开始：`bash lab/02-smoke-test/deploy.sh` (会以 `--reconfigure` 重新部署)

## 第 7 步 · 清理

```bash
bash lab/02-smoke-test/destroy.sh
```

**看到这样就对了：**

![smoke test destroyed](../../assets/screenshots/m1-00-07-destroy.png)

## 第 8 步 · 第一家公司：Garage Labs

```
[pc1] 10.0.1.10 ── [gw] ── [sw] ──┬── [web] 10.0.2.10  nginx
 办公室 LAN        路由器  交换机 ├── [dns] 10.0.2.53  BIND9 (garage.lan)
                                  └── [db]  10.0.2.20  PostgreSQL
```

```bash
./outage lab up garage-labs           # 第一次需要拉取 4 个镜像，会花几分钟
```

预期结果：`Health: 4/4`

玩一个场景。命令请 **逐行** 执行，等上一条结束后再执行下一条：

```bash
./outage play garage-labs --level easy
./outage check                         # 显示哪些检查是红色
./outage shell pc1                     # 调查并修复
./outage hint                          # 卡住时才用 (−150 分)
./outage check                         # RECOVERED! → 分数和等级
./outage report                        # 事后复盘：原因、修复、预防
./outage lab down
```

遇到问题？ → [08 故障排除](../../../docs/08-Troubleshooting/README/README.zh-CN.md)

**看到这样就对了：**

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

## 第 9 步 · 所有公司，以及保持最新

每家公司都搭建一次，确认能健康启动。一次只需运行一家：`./outage lab down <公司>` 可释放内存。

```bash
./outage lab up nightshift-corp
```

![Nightshift Corp. Health 6/6](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

```bash
./outage lab down nightshift-corp
```

```bash
./outage lab up maple-high
```

![Maple High Health 7/7](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

之后用 `git pull` 获取新公司和修复：

```bash
git pull
```

![git pull](../../assets/screenshots/m1-01-02-pull-31-files.png)

![git pull, new scenarios](../../assets/screenshots/m1-02-01-pull-harder-scenarios.png)

不时检查剩余磁盘空间——镜像和实验环境都占空间：

```bash
df -h /
```

![df -h](../../assets/screenshots/m1-00-08-disk.png)
