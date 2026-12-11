#!/bin/sh
# maple-dhcpd start|stop|restart|status [students|staff]   (both networks when none is given)
# One busybox udhcpd per network; configs in /etc/maple/udhcpd-<network>.conf
action=$$1
nets=$${2:-students staff}
if command -v udhcpd >/dev/null 2>&1; then d=udhcpd; else d="busybox-extras udhcpd"; fi
mkdir -p /var/lib/udhcpd /var/run
for n in $$nets; do
    conf=/etc/maple/udhcpd-$$n.conf
    pidf=/var/run/udhcpd-$$n.pid
    case "$$action" in
        stop|restart)
            [ -f "$$pidf" ] && kill "$$(cat "$$pidf")" 2>/dev/null
            rm -f "$$pidf"
            sleep 1 ;;
    esac
    case "$$action" in
        start|restart)
            touch "/var/lib/udhcpd/$$n.leases"
            $$d "$$conf" </dev/null >/dev/null 2>&1 || { echo "udhcpd failed for $$n"; exit 1; } ;;
        status)
            if [ -f "$$pidf" ] && kill -0 "$$(cat "$$pidf")" 2>/dev/null; then echo "$$n: running"; else echo "$$n: stopped"; fi ;;
    esac
done
