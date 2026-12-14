**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 11 · Browser and Windows editions

OUTAGE-Bench breaks real Linux servers, so a Linux machine always runs somewhere. These two editions put that machine where it is easiest for you:

| Edition | Where Linux runs | You need | Good for |
|---|---|---|---|
| 🌐 **Browser** (GitHub Codespaces) | a cloud machine from GitHub | a GitHub account and a browser | trying it in 5 minutes, any computer |
| 🪟 **Windows app** | WSL 2 on your own PC | Windows 10/11, virtualization on, admin rights once | playing offline on your PC |
| 🖥 VMware (the classic way) | a VM on your PC | see [10 · Step by Step](../10-Step-by-Step/README.md) | full control, snapshots |

Games, scores and the leaderboard are the same in every edition.

---

## 🌐 Browser edition (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1)

1. Click the button above (or on the README) and sign in to GitHub.
2. Keep the suggested machine (4 cores) and click **Create codespace**. The first start takes a few minutes; VS Code opens in your browser.
3. The terminal at the bottom shows a short welcome. Run one line at a time:

```bash
./outage lab up garage-labs
```

```bash
./outage play garage-labs --level easy
```

4. **Web screen:** run `./outage web --host 0.0.0.0`, open the **PORTS** tab, click the globe next to port **8765**, and add the `?token=...` part from the terminal to the address.

**Cost.** Codespaces is billed to *your* GitHub account, not to this project. Personal accounts get a free monthly amount of core hours and storage; when it is used up, codespaces stop until next month unless you set a spending limit. Stop the codespace when you take a break (*Codespaces → … → Stop*) - a 4-core machine uses 4 core hours per hour.

**Limits.** Codespaces has no nested virtualization; OUTAGE-Bench does not need it. If a company with VLANs (Nightshift Corp., Maple High) does not come up healthy in a codespace, the cloud machine's kernel may lack a module - use the Windows app or VMware for those.

---

## 🪟 Windows app

The app is a small launcher. It prepares WSL 2 (Linux inside Windows), installs Debian, Docker and containerlab there, and opens the web screen in your browser. Running it again only does what is still missing.

1. Download **OUTAGE-Bench.exe** from the newest [Release](https://github.com/jongwooish/OUTAGE-Bench/releases). (Prefer a script? `OUTAGE-Bench.ps1` is attached too - it is the same code.)
2. Check the download against `SHA256SUMS.txt` from the same release (PowerShell: `Get-FileHash .\OUTAGE-Bench.exe`).
3. **First time only:** right-click → **Run as administrator**. If WSL is missing, it is installed and Windows asks for a restart. After the restart, start the app again (normal double-click is enough from now on).
4. Wait while Debian, Docker and containerlab are installed (5-10 minutes the first time).
5. Your browser opens `http://localhost:8765/?token=...` - the web screen. Keep the app window open while you play; close it to stop.

**Windows SmartScreen** may warn because the app is not code-signed. Click *More info → Run anyway* only if the checksum matches the release.

**Command line instead of the web screen:**

```powershell
.\OUTAGE-Bench.exe -Shell
```

opens a Linux shell in OUTAGE-Bench, where every `./outage` command from the other guides works.

**Before you start:**

| Check | How |
|---|---|
| Virtualization is on | Task Manager → Performance → CPU → *Virtualization: Enabled* |
| Enough memory | 16 GB RAM recommended (WSL takes what the labs need) |
| Disk | about 20 GB free |

**When something goes wrong**

| What you see | What to do |
|---|---|
| "WSL is not installed yet ... Run as administrator" | Run the app once as administrator, then restart Windows. |
| "Could not install Debian" | Turn on virtualization in the BIOS/UEFI; restart and try again. |
| A step failed inside Linux | Run `OUTAGE-Bench.exe -Shell` and look at the message; [08 Troubleshooting](../08-Troubleshooting/README.md) covers the Linux side. |
| The browser shows nothing | Wait a few more seconds and reload; the address must include `?token=`. |

---

## ✅ Official runs (for maintainers)

The workflow **official-bench** (Actions tab → *official-bench* → *Run workflow*) lets AI models play on a GitHub-hosted runner and opens a pull request with the results in `data/results/official/` (✅ on the leaderboard).

- Free models: GitHub Models through the workflow's own token. The list is in [`bench/official.toml`](../../bench/official.toml) and is checked against the live catalog at run time.
- Paid models from [`bench/roster.toml`](../../bench/roster.toml) join only when their key is set as an Actions secret (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, ...). Keys never go into the repository.
- It also runs once a month on Garage Labs with the free models. Transcripts are attached to every run for 30 days.

More: [07 · Bench](../07-Bench/README.md) · [10 · Step by Step](../10-Step-by-Step/README.md)
