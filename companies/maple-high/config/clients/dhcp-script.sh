#!/bin/sh
# Called by udhcpc: applies the address, gateway and DNS the DHCP server hands out.
# udhcpc sets interface, ip, mask, router, dns and domain in the environment.
# shellcheck disable=SC2154
case "$$1" in
    deconfig)
        ip addr flush dev "$$interface" ;;
    bound|renew)
        ip addr flush dev "$$interface"
        ip addr add "$$ip/$${mask:-24}" dev "$$interface"
        for r in $$router; do ip route replace default via "$$r" dev "$$interface"; break; done
        if [ -n "$$dns" ]; then
            : > /etc/resolv.conf
            for d in $$dns; do echo "nameserver $$d" >> /etc/resolv.conf; done
            [ -n "$$domain" ] && echo "search $$domain" >> /etc/resolv.conf
        fi ;;
esac
exit 0
