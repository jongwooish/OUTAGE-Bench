**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 06 · Configuration

Step by step from an empty PC to your first practice outage.

## Step 1 · Create the VM

VMware Workstation → **Create a New Virtual Machine**

| Item | Value |
|---|---|
| Installer | Debian 13 netinst ISO (amd64) |
| CPU | 4 or more |
| Memory | 8 GB or more (16 GB recommended) |
| Disk | 60 GB or more |
| Network | NAT |

Then open **VM Settings → Processors** and enable **Virtualize Intel VT-x/EPT or AMD-V/RVI**. It is not needed yet, but later Windows Server nodes will use it.

**What you should see:**

![VMware VM settings](../assets/screenshots/m1-00-01-vm-resources.png)

## Step 2 · Install Debian 13

- **Leave the root password empty.** The first user then gets `sudo` automatically.
  (If you set a root password, that's fine too: the lab scripts also run as `root`.)
- The small **netinst** image is recommended. If you install from a DVD/BD image, a `cdrom:` package source is left behind; `setup-host.sh` disables it for you.
- In *Software selection* choose **SSH server** and **standard system utilities**. A desktop is optional.

After installation, log in and check:

```bash
grep -E 'PRETTY_NAME|VERSION_CODENAME' /etc/os-release   # Debian 13 / trixie
sudo whoami                                             # root
ip -br a                                                # the VM's IP address
```

**What you should see:**

![Debian 13 login with nproc and free](../assets/screenshots/m1-00-02-vm-specs.png)

## Step 3 · Get OUTAGE-Bench

```bash
sudo apt-get install -y git
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
```

> Tip: you can work from your own PC over SSH: `ssh <user>@<VM-IP>`.

**What you should see:**

![git clone](../assets/screenshots/m1-00-03-git-clone.png)

## Step 4 · Install Docker and containerlab

```bash
bash lab/01-host-setup/setup-host.sh
```

| Order | What the script does |
|---|---|
| 1 | installs base tools (curl, jq, git, tcpdump, dig …) |
| 2 | installs **Docker Engine** from the official Docker repository (signed) |
| 3 | adds your user to the `docker` group |
| 4 | installs **containerlab** from the official containerlab apt repository |
| 5 | pulls the FRR router image |
| 6 | prints a version summary |

> The containerlab repository is added with `[trusted=yes]`, as the official containerlab install guide shows. It means the repository signature is not verified. The Docker repository is verified with its signing key.

**Log out and log back in**, then check:

```bash
docker run --rm hello-world   # works without sudo
containerlab version
```

**What you should see:**

![setup-host.sh summary](../assets/screenshots/m1-00-04-setup-rerun.png)

## Step 5 · Smoke test (two routers, OSPF)

```
   [ r1 ]  lo 1.1.1.1                    [ r2 ]  lo 2.2.2.2
      eth1 10.0.12.1/30 ─────────────── eth1 10.0.12.2/30
                      OSPF area 0
```

```bash
bash lab/02-smoke-test/deploy.sh
bash lab/02-smoke-test/verify.sh
```

| # | Check |
|---|---|
| 1 | both containers are running |
| 2 | OSPF neighbor state is **Full** |
| 3 | each router learned the other's loopback via OSPF |
| 4 | ping 1.1.1.1 → 2.2.2.2 works |

Expected result: **PASS 6 / FAIL 0**. This check is a small version of the OUTAGE-Bench checker.

Look inside a router:

```bash
sudo docker exec -it clab-outage-smoke-r1 vtysh
show ip ospf neighbor
show ip route
```

**What you should see:**

![smoke test deploy](../assets/screenshots/m1-00-05-deploy.png)

![verify.sh PASS 6 / FAIL 0](../assets/screenshots/m1-00-06-verify-pass.png)

## Step 6 · Your first outage

```bash
bash lab/03-first-outage/break.sh   # a ticket arrives
# find the cause and fix it
bash lab/03-first-outage/check.sh   # recovered? how long did it take?
```

Hints: `lab/03-first-outage/hints.md` · Answer (after you recover): `lab/03-first-outage/answer.md`

Start again from a clean state: `bash lab/02-smoke-test/deploy.sh` (it redeploys with `--reconfigure`).

## Step 7 · Clean up

```bash
bash lab/02-smoke-test/destroy.sh
```

**What you should see:**

![smoke test destroyed](../assets/screenshots/m1-00-07-destroy.png)

## Step 8 · Your first company: Garage Labs

```
[pc1] 10.0.1.10 ── [gw] ── [sw] ──┬── [web] 10.0.2.10  nginx
 office LAN        router  switch ├── [dns] 10.0.2.53  BIND9 (garage.lan)
                                  └── [db]  10.0.2.20  PostgreSQL
```

```bash
./outage lab up garage-labs           # first time: pulls 4 images (a few minutes)
```

Expected: `Health: 4/4`.

Play one scenario. Run the commands **one at a time** — wait until each one finishes:

```bash
./outage play garage-labs --level easy
./outage check                         # shows which checks are red
./outage shell pc1                     # investigate, then fix it
./outage hint                          # only if you are stuck (−150)
./outage check                         # RECOVERED! → score and rank
./outage report                        # postmortem: cause, fix, prevention
./outage lab down
```

Something went wrong? → [08 Troubleshooting](../../docs/08-Troubleshooting/README.md)

**What you should see:**

![lab up garage-labs Health 4/4](../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

## Step 9 · Every company, and staying up to date

Build each company once to see that it comes up healthy. Only one needs to run at a time: `./outage lab down <company>` frees the memory.

```bash
./outage lab up nightshift-corp
```

![Nightshift Corp. Health 6/6](../assets/screenshots/m5-01-01-nightshift-lab-up.png)

```bash
./outage lab down nightshift-corp
```

```bash
./outage lab up maple-high
```

![Maple High Health 7/7](../assets/screenshots/m5-03-01-maple-high-lab-up.png)

Later, `git pull` brings new companies and fixes:

```bash
git pull
```

![git pull](../assets/screenshots/m1-01-02-pull-31-files.png)

![git pull, new scenarios](../assets/screenshots/m1-02-01-pull-harder-scenarios.png)

Check free disk space now and then - images and labs need room:

```bash
df -h /
```

![df -h](../assets/screenshots/m1-00-08-disk.png)
