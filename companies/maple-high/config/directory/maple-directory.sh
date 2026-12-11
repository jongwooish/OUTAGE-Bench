#!/bin/sh
# maple-directory start|stop|restart|status   - the sign-in service (python3 /etc/maple/directory.py)
pidf=/var/run/directory.pid
case "$$1" in
    stop|restart)
        [ -f "$$pidf" ] && kill "$$(cat "$$pidf")" 2>/dev/null
        rm -f "$$pidf"
        sleep 1 ;;
esac
case "$$1" in
    start|restart)
        python3 /etc/maple/directory.py </dev/null >>/var/log/directory.log 2>&1 &
        echo $$! > "$$pidf"
        sleep 1
        kill -0 "$$(cat "$$pidf")" 2>/dev/null || { echo "directory did not start, see /var/log/directory.log"; exit 1; } ;;
    status)
        if [ -f "$$pidf" ] && kill -0 "$$(cat "$$pidf")" 2>/dev/null; then echo "running"; else echo "stopped"; fi ;;
esac
