**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 10 · Step by Step: from an empty PC to the leaderboard

This guide goes slowly. It assumes you have never used VMware or Debian before.
Follow the parts in order. Each part ends with a **✅ Check** — do not go on until it passes.

| Part | What you do | Time |
|---|---|---|
| [1](#part-1--what-you-need) | Check your PC | 5 min |
| [2](#part-2--install-vmware-workstation) | Install VMware Workstation | 10 min |
| [3](#part-3--create-the-virtual-machine) | Create the virtual machine | 10 min |
| [4](#part-4--install-debian-13) | Install Debian 13 | 20 min |
| [5](#part-5--connect-from-your-pc-with-ssh) | Connect from your PC with SSH | 5 min |
| [6](#part-6--install-outage-bench) | Install OUTAGE-Bench | 15 min |
| [7](#part-7--play-your-first-outage) | Play your first outage | 15 min |
| [8](#part-8--the-web-screen) | Use the web screen from your PC's browser | 5 min |
| [9](#part-9--let-a-free-local-ai-play) | Let a free local AI play | 20 min |
| [10](#part-10--send-your-results-to-the-leaderboard) | Send your results to the leaderboard | 5 min |
| [11](#part-11--stop-save-and-come-back) | Stop, save and come back | 2 min |

> **Golden rule:** paste and run commands **one line at a time**, and wait until each one finishes (you see the prompt `$` or `#` again). Pasting a whole block at once can lose lines.

---

## Part 1 · What you need

**How it works.** OUTAGE-Bench builds a small *virtual company* (routers, a switch, a web server, DNS, a database) out of containers, breaks something on purpose, and asks you — or an AI — to fix it. All of this runs inside **one Linux virtual machine (VM)** on your PC, so nothing on your real PC is touched.

```
 Your PC (Windows)
 └── VMware Workstation
     └── VM: Debian 13           ← everything happens here
         ├── Docker + containerlab
         └── virtual company: pc1 · gw · sw · web · dns · db
```

| Item | Minimum | Better |
|---|---|---|
| PC memory (RAM) | 16 GB | 32 GB |
| Free disk | 80 GB | 150 GB |
| CPU | 4 cores with virtualization (Intel VT-x / AMD-V) | 8 cores |
| Internet | needed during setup | |

**Is virtualization turned on?** On Windows, open **Task Manager → Performance → CPU** and look for **Virtualization: Enabled**. If it says *Disabled*, turn on *Intel VT-x* or *SVM (AMD-V)* in your PC's BIOS/UEFI setup.

✅ **Check:** Task Manager shows *Virtualization: Enabled*.

---

## Part 2 · Install VMware Workstation

1. Download **VMware Workstation Pro** for Windows from Broadcom's website. It is free for personal use; you need a free Broadcom account to download it.
2. Run the installer and keep the default options. Restart the PC if it asks.
3. Download the Debian installer while you wait: go to **https://www.debian.org/download** and get the **netinst ISO for amd64** (`debian-13.x.x-amd64-netinst.iso`, about 700 MB).

✅ **Check:** VMware Workstation opens, and the `.iso` file is in your *Downloads* folder.

---

## Part 3 · Create the virtual machine

In VMware Workstation click **File → New Virtual Machine…** and answer the wizard:

| Wizard screen | Choose |
|---|---|
| Type of configuration | **Typical** |
| Install from | **Installer disc image file (iso)** → *Browse…* → the Debian `.iso` |
| Guest operating system | **Linux**, version **Debian 12.x 64-bit** (or the newest *Debian* in the list — this is only a label) |
| Virtual machine name | `OUTAGE-Bench` |
| Disk size | **80 GB**, *Store virtual disk as a single file* |

On the last screen click **Customize Hardware…** before *Finish*:

| Hardware | Set to |
|---|---|
| Memory | **8192 MB** (8 GB). Use **12–16 GB** if you plan Part 9 (local AI). |
| Processors | **4** cores in total (e.g. 1 processor × 4 cores) |
| Processors → *Virtualize Intel VT-x/EPT or AMD-V/RVI* | ✔ on (not needed today, ready for later) |
| Network Adapter | **NAT** |
| Sound card, Printer | can be removed |

Click **Close → Finish**. If VMware offers *Easy Install*, it is not used for Debian; that is fine.

**What you should see:** Example VM: 8 GB memory, 4 processors, NAT. This test VM has a 20 GB disk; 80 GB leaves room for every company.

![VMware VM settings](../assets/screenshots/m1-00-01-vm-resources.png)

✅ **Check:** the VM `OUTAGE-Bench` appears in the library on the left with 8 GB memory, 4 processors, 80 GB disk and NAT.

---

## Part 4 · Install Debian 13

Click **Power on this virtual machine**. Click inside the VM window to type in it; press **Ctrl + Alt** to get your mouse back.

Go through the installer like this (use the arrow keys, **Space** to tick, **Enter** to continue):

| Installer screen | Answer |
|---|---|
| Boot menu | **Graphical install** |
| Language / Location / Keyboard | your own choice |
| Hostname | `outage` (any name works) |
| Domain name | leave **empty** |
| Root password | leave **empty** → your user gets `sudo` automatically |
| Full name / Username | e.g. `player` — remember it |
| Password | choose one and remember it |
| Partitioning | **Guided – use entire disk** → the only disk → **All files in one partition** → **Finish partitioning** → **Yes** |
| Package manager | a mirror in your country → `deb.debian.org` is fine → proxy **empty** |
| Popularity contest | **No** |
| Software selection | ☐ *Debian desktop environment* (untick, not needed) · ☑ **SSH server** · ☑ **standard system utilities** |
| Install GRUB | **Yes** → `/dev/sda` |
| Installation complete | **Continue** — the VM restarts |

After the restart you see a text login. Type your username and password (the password does not show while you type — that is normal).

Find the VM's IP address and write it down:

```bash
ip -br a
```

Look at the line that is not `lo`, for example `ens33  UP  192.168.126.135/24`. Your IP is the part before `/24` (`192.168.126.135` here).

**What you should see:**

![Debian 13 login with nproc and free](../assets/screenshots/m1-00-02-vm-specs.png)

✅ **Check:** `sudo whoami` prints `root`, and you have the VM's IP written down.

---

## Part 5 · Connect from your PC with SSH

Typing in the VMware window works, but copy-and-paste is much easier from your PC's own terminal.

1. On Windows open **Terminal** (or PowerShell).
2. Connect (use your username and the IP from Part 4):

```bash
ssh player@192.168.126.135
```

3. The first time it asks `Are you sure you want to continue connecting?` → type `yes`. Then enter your password.

From now on, **every command in this guide runs in this SSH window**, inside the VM.

> 💡 **Make a snapshot now.** In VMware: **VM → Snapshot → Take Snapshot…**, name it `clean Debian`. If anything goes badly wrong later, you can come back to this point in seconds.

✅ **Check:** your terminal prompt shows something like `player@outage:~$`.

---

## Part 6 · Install OUTAGE-Bench

**Step 6-1 · Download the project**

```bash
sudo apt-get install -y git
```

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
```

```bash
cd OUTAGE-Bench
```

**Step 6-2 · Install Docker and containerlab** (one script does everything; it takes a few minutes)

```bash
bash lab/01-host-setup/setup-host.sh
```

It installs base tools, Docker Engine (from Docker's signed repository), containerlab, adds you to the `docker` group, and prints a version summary at the end.

**Step 6-3 · Log out and log back in** — this is needed so your new `docker` group works.

```bash
exit
```

```bash
ssh player@192.168.126.135
```

```bash
cd OUTAGE-Bench
```

**Step 6-4 · Test the lab with two virtual routers**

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

**Step 6-5 · Build the first virtual company, Garage Labs** (the first time it downloads 4 images — a few minutes)

```bash
./outage lab up garage-labs
```

```
[pc1] ── [gw] ── [sw] ──┬── [web]  nginx
 office   router  switch ├── [dns]  BIND9
                         └── [db]   PostgreSQL
```

**What you should see:**

![setup-host.sh summary](../assets/screenshots/m1-00-04-setup-rerun.png)

![verify.sh PASS 6 / FAIL 0](../assets/screenshots/m1-00-06-verify-pass.png)

![lab up garage-labs Health 4/4](../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

✅ **Check:** `hello-world` prints *Hello from Docker!*, `verify.sh` shows **PASS 6 / FAIL 0**, and `lab up` ends with **Health: 4/4**.

> 💡 Take another snapshot: `OUTAGE-Bench installed`.

---

## Part 7 · Play your first outage

**7-1 · Start a game.** This resets the company, breaks something, and shows you a ticket. **The clock starts now.**

```bash
./outage play garage-labs --level easy
```

Read the ticket carefully — it describes what users see, never the cause.

**7-2 · Ask the checker what is red.**

```bash
./outage check
```

It lists the health checks and which ones fail. When all are green, you have won.

**7-3 · Investigate.** Open a shell on a node. The nodes are `pc1`, `gw`, `sw`, `web`, `dns` and `db`.

```bash
./outage shell pc1
```

You are now *inside* that node. Use normal Linux tools to follow the problem, for example `ip a`, `ip route`, `ping`, `dig`, `curl`. Type `exit` to go back to the VM. Then open the next node you suspect.

> Work like an engineer on call: start from what the user sees (`pc1`), and follow the path step by step (router → switch → server). Every command you run through `shell` or `run` is recorded for the postmortem.

**7-4 · Fix it** on the node where you found the cause, then check again:

```bash
./outage check
```

When it says **RECOVERED!**, the clock stops and you get your score and rank.

**Stuck?**

| Command | What it does | Cost |
|---|---|---|
| `./outage hint` | shows the next hint | −150 points each |
| `./outage giveup` | ends the game and shows the cause | rank F |
| `./outage status` | shows the current game and time | free |

**7-5 · Read the postmortem** — cause, fix, timeline and prevention:

```bash
./outage report
```

**How points work:** you start with 1000. Easy gives you 5 free minutes (normal 10, hard 15); after that you lose 1 point every 2 seconds. Hints cost 150, risky commands (for example deleting things blindly) cost 100. Rank: S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D below.

Try `--level normal` and `--level hard` next. `./outage list` shows all scenarios. `--seed 42` replays the exact same game.

**What you should see:**

![a ticket arrives](../assets/screenshots/m1-02-02-e1-ticket.png)

<details>
<summary><b>Spoiler:</b> a full game, screen by screen (Garage Labs h1)</summary>

The ticket arrives.

![The ticket arrives](../assets/screenshots/m1-02-08-h1-ticket.png)

`./outage check`: 3 of 5 checks pass.

![/outage check`: 3 of 5 checks pass](../assets/screenshots/m1-02-09-h1-check-3of5.png)

One fault fixed: 4 of 5.

![One fault fixed: 4 of 5](../assets/screenshots/m1-02-10-h1-mtu-fixed.png)

Second fault fixed - still 4 of 5, there is a third.

![Second fault fixed - still 4 of 5, there is a third](../assets/screenshots/m1-02-11-h1-dns-fixed.png)

All fixed: RECOVERED, with time and points.

![All fixed: RECOVERED, with time and points](../assets/screenshots/m1-02-12-h1-recovered.png)

The postmortem and `lab down`.

![The postmortem and `lab down](../assets/screenshots/m1-02-13-h1-report-lab-down.png)

</details>

✅ **Check:** you saw **RECOVERED!** (or gave up) and `./outage report` shows the postmortem.

---

## Part 8 · The web screen

Everything above can also be done in a browser on your PC.

```bash
./outage web --host 0.0.0.0
```

It prints an address such as:

```
OUTAGE-Bench web is running. Open:

  http://192.168.126.135:8765/?token=K7Q2M9XW4P
```

1. Copy the **whole** address, including `?token=…`, into the browser on your PC (Chrome, Edge …).
2. The token is a password for this screen. Type it exactly; it changes every time you start `web`.
3. Keep the SSH window open while you use it. Press **Ctrl + C** in it to stop the web screen.

The web screen shows your models, lets you start AI runs, lists results, and makes a submission for the leaderboard.

**What you should see:**

![the web screen in a browser](../assets/screenshots/m4-01-01-web-screen.png)

✅ **Check:** the OUTAGE-Bench page opens in your PC's browser.

---

## Part 9 · Let a free local AI play

You do not need a paid API key. **Ollama** runs a small model inside the VM for free. It is slower than a cloud model, but it costs nothing.

> Give the VM more memory first: shut it down (`sudo poweroff`), set **Memory to 12–16 GB** in *VM Settings*, and start it again.

**9-1 · Install Ollama and download a small model** (about 2.5 GB)

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

```bash
ollama pull qwen3:4b
```

**9-2 · Check that OUTAGE-Bench sees it.** Local models are found automatically — no key, no wizard.

```bash
./outage model list
```

You should see `qwen3:4b (Ollama)` marked as ready.

**9-3 · Let it play one scenario**

```bash
./outage bench --model qwen3:4b --scenario e1 --seeds 1
```

It shows how many runs will start and asks `Start? [y/N]` → type `y`.

Or pick from a list with `./outage bench --pick`, or press **Run** in the web screen.

The AI gets the same ticket and only four tools: read the ticket, read the alerts, run one command on a node, and submit a report. It plays by the same rules and the same score as you. A run stops after 60 tool calls or 30 minutes.

> Paid or free cloud models (Anthropic, OpenAI, Gemini, GitHub Models, Groq, OpenRouter …) are added with `./outage model add`. Keys stay only on your machine. See [07 Bench](../07-Bench/README.md).

**What you should see:**

![model list with an Ollama model ready](../assets/screenshots/m3-01-01-model-list-ollama-ready.png)

✅ **Check:** the run ends with a result line (recovered or not, time, points).

---

## Part 10 · Send your results to the leaderboard

Every finished game — yours and your models' — is saved in the VM. **Nothing is sent until you choose to.**

1. Make the submission text:

```bash
./outage submit
```

(`./outage submit --list` shows what would be sent first; the web screen has a **Make a submission** button.)

2. Copy the whole text it prints.
3. On GitHub, open the repository → **Issues → New issue → 📊 Result submission**, paste the text into the form, and submit it.
4. A bot checks everything again (score, recorded commands, no keys or private data) and opens a pull request. When the maintainer merges it, your result appears on **[the leaderboard](https://jongwooish.github.io/OUTAGE-Bench/)** with a replay of every command.

**What you should see:**

![the bot comment and the pull request](../assets/screenshots/m4-01-02-bot-comment-and-pr.png)

✅ **Check:** the bot comments on your issue that the results passed the checks.

---

## Part 11 · Stop, save and come back

**Stop for today:**

```bash
./outage lab down
```

```bash
sudo poweroff
```

**Come back later:** start the VM in VMware, connect with SSH (Part 5), then:

```bash
cd OUTAGE-Bench
```

```bash
git pull
```

```bash
./outage lab up garage-labs
```

`git pull` gets the newest scenarios and fixes.

---

## When something goes wrong

| What you see | What to do |
|---|---|
| `permission denied ... docker.sock` | You did not log out and in after setup (Step 6-3). Do it now. |
| `ssh: connect ... timed out` | The VM is off or the IP changed. Run `ip -br a` in the VMware window. |
| Lines are missing after pasting | Paste **one line at a time**. |
| The web page does not open on your PC | Did you start it with `--host 0.0.0.0`? Is the IP the VM's IP? Is the full `?token=…` part there? |
| `Health` is not 4/4 | Run `./outage lab reset`. |
| The disk is full | `df -h` to see it; `docker system prune` frees old images. |
| Anything else | Go back to a snapshot, or see [08 Troubleshooting](../08-Troubleshooting/README.md). |

More: [02 How to Use](../02-How-to-Use/README.md) (every command) · [07 Bench](../07-Bench/README.md) (AI models).
