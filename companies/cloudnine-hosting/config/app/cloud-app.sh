#!/bin/sh
# cloud-app start|stop|restart|status   - the shop (python3 /etc/cloud/cloud_app.py serve)
pidf=/var/run/cloud-app.pid
case "$$1" in
    stop|restart)
        [ -f "$$pidf" ] && kill "$$(cat "$$pidf")" 2>/dev/null
        rm -f "$$pidf"
        sleep 1 ;;
esac
case "$$1" in
    start|restart)
        python3 /etc/cloud/cloud_app.py serve </dev/null >>/var/log/cloud-app.log 2>&1 &
        echo $$! > "$$pidf"
        sleep 1
        kill -0 "$$(cat "$$pidf")" 2>/dev/null || { echo "cloud-app did not start, see /var/log/cloud-app.log"; exit 1; } ;;
    status)
        if [ -f "$$pidf" ] && kill -0 "$$(cat "$$pidf")" 2>/dev/null; then echo "running"; else echo "stopped"; fi ;;
esac
