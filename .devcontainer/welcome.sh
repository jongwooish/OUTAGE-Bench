#!/usr/bin/env bash
# Shown when the codespace opens. With --check: make sure the tools are there.
set -u
if [ "${1:-}" = "--check" ]; then
    python3 --version && docker --version && containerlab version | head -n 3 && ./outage --version
    exit $?
fi
cat <<'TXT'

  OUTAGE-Bench is ready in your browser. Run one line at a time:

    ./outage lab up garage-labs              build the first company (a few minutes the first time)
    ./outage play garage-labs --level easy   a ticket arrives, the clock starts
    ./outage check                           which checks are still red?

  Web screen:  ./outage web --host 0.0.0.0
               then open port 8765 in the PORTS tab and add ?token=... from the output.

  Guide: docs/11-Browser-and-Windows/README.md
TXT
