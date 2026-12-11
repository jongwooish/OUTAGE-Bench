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

Still stuck? Open a 🐞 Bug report: [issue guide](../../.github/issue-guide/README.md)
