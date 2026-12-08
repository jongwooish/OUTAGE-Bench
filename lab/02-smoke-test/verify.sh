#!/usr/bin/env bash
# Verify the OUTAGE-Bench smoke-test lab.
# A tiny preview of the OUTAGE checker: collect state from the routers,
# compare it with the expected state, print PASS/FAIL.
set -uo pipefail
SUDO=""; [[ "$(id -u)" -eq 0 ]] || SUDO="sudo"   # works as root or as a sudo user
cd "$(dirname "$0")" || exit 1

LAB="outage-smoke"
R1="clab-${LAB}-r1"
R2="clab-${LAB}-r2"
TIMEOUT="${TIMEOUT:-60}"
REPORT="verify-result.txt"

pass=0; fail=0
ok()  { printf '  \033[1;32m[PASS]\033[0m %s\n' "$*"; echo "[PASS] $*" >>"$REPORT"; pass=$((pass+1)); }
ng()  { printf '  \033[1;31m[FAIL]\033[0m %s\n' "$*"; echo "[FAIL] $*" >>"$REPORT"; fail=$((fail+1)); }
dx()  { ${SUDO} docker exec "$@"; }

: >"$REPORT"
echo "OUTAGE-Bench smoke verify - $(date -u +%Y-%m-%dT%H:%M:%SZ)" >>"$REPORT"

echo "== 1. Containers"
for c in "$R1" "$R2"; do
  if [[ "$(${SUDO} docker inspect -f '{{.State.Running}}' "$c" 2>/dev/null)" == "true" ]]; then
    ok "$c running"
  else
    ng "$c not running (run: bash deploy.sh)"
  fi
done

echo "== 2. OSPF adjacency (waiting up to ${TIMEOUT}s)"
full=0
for ((i=0; i<TIMEOUT; i+=5)); do
  if dx "$R1" vtysh -c "show ip ospf neighbor" 2>/dev/null | grep -q "Full"; then
    full=1; break
  fi
  sleep 5
done
if [[ $full -eq 1 ]]; then ok "r1 <-> r2 OSPF neighbor Full"; else ng "OSPF neighbor not Full"; fi

echo "== 3. Routing tables"
if dx "$R1" vtysh -c "show ip route 2.2.2.2/32" 2>/dev/null | grep -q "ospf"; then
  ok "r1 learned 2.2.2.2/32 via OSPF"
else
  ng "r1 has no OSPF route to 2.2.2.2/32"
fi
if dx "$R2" vtysh -c "show ip route 1.1.1.1/32" 2>/dev/null | grep -q "ospf"; then
  ok "r2 learned 1.1.1.1/32 via OSPF"
else
  ng "r2 has no OSPF route to 1.1.1.1/32"
fi

echo "== 4. End-to-end (loopback -> loopback)"
if dx "$R1" ping -c 3 -W 2 -I 1.1.1.1 2.2.2.2 >/dev/null 2>&1; then
  ok "ping 1.1.1.1 -> 2.2.2.2"
else
  ng "ping 1.1.1.1 -> 2.2.2.2"
fi

echo
echo "== Reference output (r1)"
dx "$R1" vtysh -c "show ip ospf neighbor" 2>/dev/null | tee -a "$REPORT"

echo
echo "Result: PASS ${pass} / FAIL ${fail}" | tee -a "$REPORT"
echo "Saved to: lab/02-smoke-test/${REPORT}"
[[ $fail -eq 0 ]]
