#!/usr/bin/env bash
# OUTAGE-Bench practice: inject the first outage into the smoke-test lab.
# A preview of how the engine "injects" a fault from a scenario file.
set -euo pipefail
SUDO=""; [[ "$(id -u)" -eq 0 ]] || SUDO="sudo"   # works as root or as a sudo user
cd "$(dirname "$0")"

R2="clab-outage-smoke-r2"
if [[ "$(${SUDO} docker inspect -f '{{.State.Running}}' "$R2" 2>/dev/null)" != "true" ]]; then
  echo "The lab is not running. First run: bash ../02-smoke-test/deploy.sh"
  exit 1
fi

# --- inject (silently) ---
${SUDO} docker exec "$R2" vtysh \
  -c "configure terminal" \
  -c "interface eth1" \
  -c "ip ospf hello-interval 5" >/dev/null

date +%s > .started_at

cat <<'TICKET'

  +-----------------------------------------------------------+
  |  PAGER  03:12  severity: HIGH                             |
  |                                                           |
  |  Ticket: "The branch office can't reach the HQ server     |
  |           (2.2.2.2) anymore."                             |
  |                                                           |
  |  r1 can no longer reach 2.2.2.2.                          |
  |  Find the cause and fix it.                               |
  +-----------------------------------------------------------+

  - It can take up to ~40 seconds before the outage shows.
  - When you think it's fixed:  bash check.sh
  - Stuck? Hints:               cat hints.md

TICKET
