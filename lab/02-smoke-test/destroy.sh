#!/usr/bin/env bash
# Remove the OUTAGE-Bench smoke-test lab and its generated files
set -euo pipefail
SUDO=""; [[ "$(id -u)" -eq 0 ]] || SUDO="sudo"   # works as root or as a sudo user
cd "$(dirname "$0")"
${SUDO} containerlab destroy -t smoke.clab.yml --cleanup
echo "Lab removed."
