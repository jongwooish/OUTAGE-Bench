#!/bin/sh
# Ask the DHCP server for an address, like a laptop that was just switched on.
if command -v udhcpc >/dev/null 2>&1; then c=udhcpc; else c="busybox udhcpc"; fi
exec $$c -i eth1 -n -q -t 3 -T 2 -s /usr/local/bin/maple-dhcp-script
