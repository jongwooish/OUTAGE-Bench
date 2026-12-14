#!/bin/sh
# Nightly sales report. The scheduler starts it at 02:00. It keeps database
# connections open while it works and starts again if it stops.
while true; do
    python3 /etc/cloud/cloud_app.py hold 4 nightly-report >>/var/log/nightly-report.log 2>&1
    sleep 5
done
