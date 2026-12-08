# Answer (read after you recover)

## Root cause
On r2, eth1 had its **OSPF Hello interval changed to 5 seconds**. r1 still uses the default of 10 seconds.

OSPF routers do not form a neighbor relationship when their Hello/Dead intervals differ. The neighbor dropped, and r1 lost its route to 2.2.2.2.

## Fix
```bash
sudo docker exec -it clab-outage-smoke-r2 vtysh
configure terminal
interface eth1
 no ip ospf hello-interval
end
```

## Prevention (goes into the postmortem)
- Keep OSPF timers at the standard values; when changing them, change both sides together.
- Monitor the OSPF neighbor count and alert when a neighbor disappears.

## How this maps to OUTAGE-Bench
This practice imitates one OUTAGE-Bench scenario by hand.

| Here | In OUTAGE-Bench |
|---|---|
| `break.sh` | scenario `inject:` |
| ticket box | `ticket:` |
| `hints.md` | `hints:` (each one costs points) |
| `check.sh` | `check:` + checker |
| `answer.md` | `rootcause:` + automatic postmortem |
| elapsed time | leaderboard record |

In the AI benchmark, an AI receives the same ticket and solves the same problem.
