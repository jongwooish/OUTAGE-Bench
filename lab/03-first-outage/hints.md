# Hints (open one at a time)

In OUTAGE-Bench every hint costs points. This is practice, so relax.

<details>
<summary>Hint 1</summary>

Traffic usually fails because there is no route. Check r1's routing table and OSPF neighbors.

```bash
sudo docker exec -it clab-outage-smoke-r1 vtysh
show ip route
show ip ospf neighbor
```
</details>

<details>
<summary>Hint 2</summary>

The OSPF neighbor is gone. For two routers to become neighbors, some values must be **identical on both sides**. Compare the interface settings on both routers.

```
show ip ospf interface eth1
```
</details>

<details>
<summary>Hint 3</summary>

Compare the **Timer intervals** line of `show ip ospf interface eth1` on r1 and r2.
</details>
