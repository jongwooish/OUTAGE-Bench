**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 08 · Troubleshooting

Problems found while building OUTAGE-Bench are collected here. Screenshots will be added as the project grows.

| Symptom | What to check |
|---|---|
| `Could not read the Docker repository` | Whether the official Docker repository serves Debian 13 (trixie) for your architecture. Run `sudo apt-get update` and read the full error. |
| A red `[x]` line with broken characters (`♦`) right after starting `setup-host.sh` | An older package refused to run as `root`, and the text console cannot show non-English text. Use the current scripts (they run as `root` or as a sudo user and print English). |
| `E: The repository 'cdrom://[Debian GNU/Linux ...]' does not have a Release file.` | Debian was installed from a DVD/BD image and a `cdrom:` package source is left in `/etc/apt/sources.list`. Current `setup-host.sh` disables it and adds the official mirror automatically. To fix it by hand: comment out the `deb cdrom:` line, add one-line sources such as `deb http://deb.debian.org/debian trixie main contrib non-free non-free-firmware` if none exist, and run `apt-get update`. |
| `E: Malformed entry 1 in sources file /etc/apt/sources.list.d/debian.sources (URI)` | The `.sources` file was typed or pasted with a typo or leading spaces. Delete it and use the one-line `deb http://...` format in `/etc/apt/sources.list`. Paste commands over SSH instead of the VMware console. |
| `usermod: user '' does not exist` while containerlab installs (as `root`) | Harmless. The containerlab package tries to add the invoking user to the `clab_admins` group; as `root` there is no such user. `root` can run containerlab anyway. |
| `./outage: No such file or directory` | Run it from the repository folder (`cd ~/OUTAGE-Bench`) and `git pull` to get the latest version. |
| `RECOVERED` after 0 seconds, or a fix seems to run before the check | You pasted several lines at once. Run the commands one at a time and wait for each one to finish. |
| `bind() to 0.0.0.0:80 failed (98: Address in use)` when starting nginx | nginx is already running. Check with `ps` before starting it again. |
| `The lab was rebuilt during the game … does not count` | `lab up` or `lab reset` ran during a game, which resets the outage. Start the scenario again. |
| `./outage lab up` ends with `Health: 3/4` or less | Wait a minute and run `./outage check`. If it stays red, run `./outage lab reset`. |
| `permission denied ... docker.sock` | You did not log in again after `setup-host.sh`. Log out and back in, or reboot. |
| FRR image cannot be pulled | The VM needs internet access (NAT). Try `ping -c 3 1.1.1.1`, then `docker pull quay.io/frrouting/frr:10.4.1` and read the error. |
| `containerlab: command not found` | Run `lab/01-host-setup/setup-host.sh` again and check its summary. |
| OSPF never reaches Full | Wait up to a minute, then run `sudo docker logs clab-outage-smoke-r1`. |
| `verify.sh` shows FAIL right after deploy | OSPF needs 10–40 seconds. Run `verify.sh` again. |

## Screenshots of real problems

### `./outage: No such file or directory`

The new version was not on GitHub yet, so `git pull` said *Already up to date*. Pull again once it is pushed.

![./outage: No such file or directory](../assets/screenshots/m1-01-01-pull-not-pushed.png)

### `RECOVERED` after 0 seconds

Several lines were pasted at once, so the fix ran before the first check. Run one line at a time.

![RECOVERED` after 0 seconds](../assets/screenshots/m1-02-07-recovered-0s-error.png)

### `bind() ... failed (98: Address in use)`

nginx was started a second time while it was already running.

![bind() ... failed (98: Address in use)](../assets/screenshots/m1-02-03-nginx-address-in-use.png)

## Problems found while building the scenarios

> ⚠️ These cases show the answers of Garage Labs scenarios. Open them only after playing - or if you hit the same problem in your own scenario.

<details>
<summary><b>Spoiler:</b> The right fix did not work: containerlab's default MTU is 9500 (Garage Labs h1)</summary>

The answer (`ip link set eth2 mtu 1500`) was applied, but the check stopped at 4/5. containerlab creates links with MTU **9500** unless told otherwise, so one port at 1500 next to ports at 9500 still dropped large frames.

![stuck at 4/5](../assets/screenshots/m1-02-05-h1-not-recovered-error.png)

![eth1/3/4 MTU 9500](../assets/screenshots/m1-02-06-h1-mtu-9500-cause.png)

Every link in every topology now sets `mtu: 1500`. If you write your own company, do the same.

</details>

<details>
<summary><b>Spoiler:</b> Recovered too early: a path around the lab through the management network (Garage Labs n2)</summary>

The game said RECOVERED before the real fix. The containers also had a management interface (eth0) from containerlab, and traffic simply went around the broken path through it.

![3/4 before the fix](../assets/screenshots/m2-01-04-n2-check-3of4-error.png)

![recovered too early](../assets/screenshots/m2-01-05-n2-recovered-too-early-error.png)

![traffic left through eth0](../assets/screenshots/m2-01-06-n2-curl-via-mgmt-cause.png)

![isolated lab, 4/4](../assets/screenshots/m2-01-08-lab-up-isolated-4of4.png)

The real fix afterwards, step by step:

![n2-check-2of4](../assets/screenshots/m2-01-09-n2-check-2of4.png)

![n2-arp-permanent](../assets/screenshots/m2-01-07-n2-arp-permanent.png)

![n2-arp-fixed-3of4](../assets/screenshots/m2-01-10-n2-arp-fixed-3of4.png)

![n2-recovered](../assets/screenshots/m2-01-11-n2-recovered.png)

Every node's eth0 is now switched off after the lab is built, so the only way between nodes is the company network. The last picture shows the isolated lab still healthy.

</details>

<details>
<summary><b>Spoiler:</b> I edited the file, but the check stays red (Garage Labs e2)</summary>

A configuration file was fixed, but nothing changed. Services read their files when they start or reload - an edited file does nothing until then.

![3/5 at the start](../assets/screenshots/m2-01-01-e2-check-3of5.png)

![file edited, still 3/5](../assets/screenshots/m2-01-02-e2-file-only-still-3of5.png)

![recovered after the reload](../assets/screenshots/m2-01-03-e2-recovered.png)

The same lesson in Garage Labs n1, and the postmortem the recorder writes:

![n1: rndc reload, recovered](../assets/screenshots/m1-02-04-n1-verified.png)

![postmortem](../assets/screenshots/m2-02-01-e2-seed7-report-recorder.png)

After editing a config, reload or restart the service (`rndc reload`, `nginx -s reload`, `maple-dhcpd restart` …) and run `./outage check` again.

</details>

<details>
<summary><b>Spoiler:</b> Full screens of the two problems above</summary>

The complete screens of the 0-second recovery and the nginx error, including the commands that were run.

![0-second recovery, full screen](../assets/screenshots/m1-02-07-h1-zero-seconds-error.png)

![nginx Address in use, full screen](../assets/screenshots/m1-02-03-e1-not-broken-error.png)

</details>

Still stuck? Open a 🐞 Bug report: [issue guide](../../.github/issue-guide/README.md)
