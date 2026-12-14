**English** | [한국어](README/README.ko.md) | [日本語](README/README.ja.md) | [简体中文](README/README.zh-CN.md) | [Français](README/README.fr.md) | [Español](README/README.es.md)

# 03 · Scenario Guide

> 🚧 Scenarios are being written for v0.1. Only the tickets are listed here — the causes stay hidden so the challenge stays fair.

Every company has five scenarios: 🟢 2 easy, 🟡 2 normal, 🔴 1 hard.

> Scenarios are deliberately hard: one command never fixes them, the symptom and the cause sit in different places, faults are stacked, and tickets may contain things that are not the problem.

## 🏠 Garage Labs
| | Ticket |
|---|---|
| 🟢 e1 | "Our website is down and customers are calling. It worked an hour ago." |
| 🟡 n1 | "Since this morning nobody in the office can open our website. The developers say they changed nothing and that it works fine from the server room." |
| 🔴 h1 | "After last night's maintenance everything is weird. The photo gallery page starts loading and then never finishes …" |
| 🟢 e2 | "Since this morning's deploy every visitor gets a 'Forbidden' page instead of our website. …" |
| 🟡 n2 | "Yesterday the network team swapped some hardware in the server room. Now the website doesn't work from the office PC. …" |

## 🏢 Nightshift Corp.
| | Ticket |
|---|---|
| 🟢 e1 | "Since the desks were moved last night, the reception PC at HQ cannot open anything …" |
| 🟢 e2 | "Nobody can open the intranet, not at HQ and not at the branch. …" |
| 🟡 n1 | "Since yesterday evening the branch office cannot reach anything at HQ …" |
| 🟡 n2 | "Nobody in the whole company can reach the internet since the provider replaced our modem this morning. …" |
| 🔴 h1 | "Since the private line to the branch was upgraded, the branch connection keeps going up and down. …" |

**Built and healthy:**

![Nightshift Corp.](../assets/screenshots/m5-01-01-nightshift-lab-up.png)

<details>
<summary>What `./outage check` shows at the start of each scenario (a light hint)</summary>

**e1**

![e1 check](../assets/screenshots/m5-02-01-nightshift-e1-check.png)

**e2**

![e2 check](../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

**n1**

![n1 check](../assets/screenshots/m5-02-03-nightshift-n1-check.png)

**n2**

![n2 check](../assets/screenshots/m5-02-04-nightshift-n2-check.png)

**h1**

![h1 check](../assets/screenshots/m5-02-05-nightshift-h1-check.png)

</details>

## 🏫 Maple High
| | Ticket |
|---|---|
| 🟢 e1 | "Laptops that were switched on this morning in the third-floor computer room have no internet …" |
| 🟢 e2 | "The whole third floor is offline: no portal, no internet, teachers cannot sign in. …" |
| 🟡 n1 | "Since the weekend server move, no teacher can sign in to the gradebook. …" |
| 🟡 n2 | "The whole school is extremely slow today. …" |
| 🔴 h1 | "Online classes on the third floor keep freezing. …" |

**Built and healthy:**

![Maple High](../assets/screenshots/m5-03-01-maple-high-lab-up.png)

<details>
<summary>What `./outage check` shows at the start of each scenario (a light hint)</summary>

**e1**

![e1 check](../assets/screenshots/m5-03-02-maple-e1-check.png)

**e2**

![e2 check](../assets/screenshots/m5-03-03-maple-e2-check.png)

**n1**

![n1 check](../assets/screenshots/m5-03-04-maple-n1-check.png)

**n2**

![n2 check](../assets/screenshots/m5-03-05-maple-n2-check.png)

**h1**

![h1 check](../assets/screenshots/m5-03-06-maple-h1-check.png)

</details>

## 🖥 CloudNine Hosting
| | Ticket |
|---|---|
| 🟢 e1 | "Since the network team cleaned up old access rules last night, customers see a database error on every page …" |
| 🟢 e2 | "Every page of the shop shows an error page with the number 502 since this morning's load balancer update. …" |
| 🟡 n1 | "Roughly every other refresh of the shop fails …" |
| 🟡 n2 | "edge1 went into planned maintenance at 09:00 … since then the whole shop is offline for customers. …" |
| 🔴 h1 | "It started with the shop showing database errors, then shop server 1 stopped answering, and now nothing works. …" |

## Fixed and random parts

| Part | Fixed or random |
|---|---|
| Company structure | fixed |
| Kind of outage | fixed |
| IP ranges, host names, fault location | random (by seed) |
