#!/usr/bin/env bash
# Deploy the OUTAGE-Bench smoke-test lab (2x FRR, OSPF)
set -euo pipefail
SUDO=""; [[ "$(id -u)" -eq 0 ]] || SUDO="sudo"   # works as root or as a sudo user
cd "$(dirname "$0")"
${SUDO} containerlab deploy -t smoke.clab.yml --reconfigure
echo
echo "Deployed. OSPF may take 10-40 seconds to come up."
echo "Next: bash verify.sh"
