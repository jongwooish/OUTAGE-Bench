#!/usr/bin/env bash
# OUTAGE-Bench practice: judge whether the outage was fixed and show the time.
set -uo pipefail
SUDO=""; [[ "$(id -u)" -eq 0 ]] || SUDO="sudo"   # works as root or as a sudo user
cd "$(dirname "$0")" || exit 1

R1="clab-outage-smoke-r1"

full=0
if ${SUDO} docker exec "$R1" vtysh -c "show ip ospf neighbor" 2>/dev/null | grep -q "Full"; then
  full=1
fi
pingok=0
if ${SUDO} docker exec "$R1" ping -c 2 -W 2 -I 1.1.1.1 2.2.2.2 >/dev/null 2>&1; then
  pingok=1
fi

if [[ $full -eq 1 && $pingok -eq 1 ]]; then
  if [[ -f .started_at ]]; then
    start=$(cat .started_at); now=$(date +%s); el=$((now - start))
    printf '\n  RECOVERED!  Time: %dm %02ds\n\n' $((el/60)) $((el%60))
    rm -f .started_at
  else
    printf '\n  The lab is healthy. (Run break.sh first to start an outage.)\n\n'
  fi
  echo "  Explanation: cat answer.md"
else
  printf '\n  Not recovered yet. (OSPF Full: %s / ping: %s)\n' \
    "$([[ $full -eq 1 ]] && echo OK || echo NO)" "$([[ $pingok -eq 1 ]] && echo OK || echo NO)"
  echo "  OSPF can take tens of seconds to come back after a fix. Try check.sh again shortly."
  echo
fi
