#!/usr/bin/env bash
# OUTAGE-Bench - host setup for Debian 13 (trixie)
# Installs: base tools, Docker Engine (official repo), containerlab (official apt repo)
# Run as root, or as a user with sudo rights:  bash lab/01-host-setup/setup-host.sh
set -euo pipefail

FRR_IMAGE="quay.io/frrouting/frr:10.4.1"

say()  { printf '\n\033[1;36m==> %s\033[0m\n' "$*"; }
warn() { printf '\033[1;33m[!] %s\033[0m\n' "$*"; }
die()  { printf '\033[1;31m[x] %s\033[0m\n' "$*"; exit 1; }

SUDO=""
if [[ "$(id -u)" -ne 0 ]]; then
  SUDO="sudo"
  command -v sudo >/dev/null || die "sudo not found. Run as root, or install sudo and add your user to the sudo group."
  sudo -v || die "sudo rights are required."
fi

# --- OS check -------------------------------------------------------------
. /etc/os-release
if [[ "${ID:-}" != "debian" ]]; then
  warn "Not Debian (${PRETTY_NAME:-unknown}). Continuing, but this environment is untested."
fi
if [[ "${VERSION_ID:-}" != "13" ]]; then
  warn "Not Debian 13 (VERSION_ID=${VERSION_ID:-?}). The reference environment is Debian 13."
fi
CODENAME="${VERSION_CODENAME:-trixie}"

# --- package sources ------------------------------------------------------
# A Debian install from a DVD/BD ISO leaves a "cdrom:" source that breaks
# apt-get update once the disc is gone. Disable it, and add the official
# network mirror if no online source is configured.
for f in /etc/apt/sources.list /etc/apt/sources.list.d/*.list; do
  [[ -f "$f" ]] || continue
  if grep -qE '^[[:space:]]*deb(-src)?[[:space:]]+cdrom:' "$f"; then
    warn "Disabling CD/DVD package source in $f"
    ${SUDO} sed -i -E 's|^([[:space:]]*deb(-src)?[[:space:]]+cdrom:)|# \1|' "$f"
  fi
done
if ! grep -rqsE '^[[:space:]]*(deb|URIs:)[[:space:]].*https?://' /etc/apt/sources.list /etc/apt/sources.list.d/; then
  say "No online package source found - adding the official Debian mirror"
  ${SUDO} tee /etc/apt/sources.list.d/debian.sources >/dev/null <<EOF
Types: deb
URIs: http://deb.debian.org/debian
Suites: ${VERSION_CODENAME:-trixie} ${VERSION_CODENAME:-trixie}-updates
Components: main contrib non-free non-free-firmware
Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg

Types: deb
URIs: http://security.debian.org/debian-security
Suites: ${VERSION_CODENAME:-trixie}-security
Components: main contrib non-free non-free-firmware
Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg
EOF
fi

# --- base tools -----------------------------------------------------------
say "Installing base tools"
${SUDO} apt-get update -y
${SUDO} apt-get install -y ca-certificates curl gnupg jq git unzip \
  iproute2 iputils-ping dnsutils tcpdump python3

# --- Docker Engine --------------------------------------------------------
if command -v docker >/dev/null 2>&1 && docker --version | grep -qi 'docker version'; then
  say "Docker is already installed: $(docker --version)"
else
  say "Installing Docker Engine (official Docker repository)"
  for pkg in docker.io docker-doc docker-compose podman-docker containerd runc; do
    ${SUDO} apt-get remove -y "$pkg" >/dev/null 2>&1 || true
  done
  ${SUDO} install -m 0755 -d /etc/apt/keyrings
  ${SUDO} curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
  ${SUDO} chmod a+r /etc/apt/keyrings/docker.asc
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/debian ${CODENAME} stable" \
    | ${SUDO} tee /etc/apt/sources.list.d/docker.list >/dev/null
  if ! ${SUDO} apt-get update -y; then
    die "Could not read the Docker repository. See docs/08-Troubleshooting."
  fi
  ${SUDO} apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
fi
${SUDO} systemctl enable --now docker

if [[ -n "$SUDO" ]] && ! id -nG "$USER" | grep -qw docker; then
  ${SUDO} usermod -aG docker "$USER"
  NEED_RELOGIN=1
fi

# --- containerlab ---------------------------------------------------------
if command -v containerlab >/dev/null 2>&1; then
  say "containerlab is already installed"
else
  say "Installing containerlab (official containerlab apt repository)"
  # Official method from containerlab.dev/install (the repo is marked trusted=yes upstream)
  echo "deb [trusted=yes] https://netdevops.fury.site/apt/ /" \
    | ${SUDO} tee /etc/apt/sources.list.d/netdevops.list >/dev/null
  ${SUDO} apt-get update -y
  ${SUDO} apt-get install -y containerlab
fi

# containerlab 0.8x uses a clab_admins group for non-root users.
# (As root its installer prints "usermod: user '' does not exist" - harmless.)
if [[ -n "$SUDO" ]] && getent group clab_admins >/dev/null && ! id -nG "$USER" | grep -qw clab_admins; then
  ${SUDO} usermod -aG clab_admins "$USER"
  NEED_RELOGIN=1
fi

# --- pre-pull router image ------------------------------------------------
say "Pulling the FRR router image: ${FRR_IMAGE}"
if ! ${SUDO} docker pull "${FRR_IMAGE}"; then
  warn "Could not pull the image. Check the VM's internet access (NAT)."
fi

# --- summary --------------------------------------------------------------
say "Summary"
echo "OS          : ${PRETTY_NAME:-unknown}"
echo "Kernel      : $(uname -r)"
echo "Docker      : $(docker --version 2>/dev/null || echo 'not found')"
echo "containerlab: $(containerlab version 2>/dev/null | grep -iE '^ *version' | head -n1 | xargs || echo 'not found')"
echo "FRR image   : $(${SUDO} docker image inspect --format '{{.RepoTags}}' "${FRR_IMAGE}" 2>/dev/null || echo 'not pulled')"

if [[ "${NEED_RELOGIN:-0}" -eq 1 ]]; then
  warn "You were added to the docker group. Log out and log back in (or reboot)."
fi
say "Done. Next: lab/02-smoke-test"
