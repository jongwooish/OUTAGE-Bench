[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 03 · 场景指南

> 🚧 正在为 v0.1 编写场景。这里只列出工单，原因保持隐藏，以保证挑战的公平。

每家公司 5 个场景：🟢 简单 2、🟡 普通 2、🔴 困难 1

> 场景是故意设计得很难的：一条命令解决不了，症状和原因不在同一个地方，故障会叠加，工单里也可能混有并不是问题的内容。

## 🏠 Garage Labs
| | 工单 |
|---|---|
| 🟢 e1 | "Our website is down and customers are calling. It worked an hour ago." (网站挂了，客户电话不断。一小时前还好好的。) |
| 🟡 n1 | "Since this morning nobody in the office can open our website. …" (从今早开始办公室里谁都打不开网站。开发人员说什么都没改，在机房访问一切正常。) |
| 🔴 h1 | "After last night's maintenance everything is weird. …" (昨晚维护之后一切都很奇怪。照片图库页面总是加载不完 …) |
| 🟢 e2 | "Since this morning's deploy every visitor gets a 'Forbidden' page instead of our website. …" (今早部署之后，所有访客看到的都是 'Forbidden' 页面而不是网站。开发人员说他只上传了新主页。) |
| 🟡 n2 | "Yesterday the network team swapped some hardware in the server room. Now the website doesn't work from the office PC. …" (昨天网络团队更换了机房的一些硬件。之后办公室电脑就打不开网站了。团队说 DNS 已经检查过两遍。) |

## 🏢 Nightshift Corp.
| | 工单 |
|---|---|
| 🟢 e1 | "昨晚调整座位后，总部前台的电脑什么都打不开 …" |
| 🟢 e2 | "内网打不开，总部和分部都不行。…" |
| 🟡 n1 | "从昨天晚上开始，分部访问不了总部的任何东西 …" |
| 🟡 n2 | "今天早上运营商换了调制解调器之后，整个公司都上不了网。…" |
| 🔴 h1 | "分部专线升级之后，分部的连接时断时续。…" |

**搭建完成且正常：**

![Nightshift Corp.](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

<details>
<summary>每个场景开始时 `./outage check` 显示的内容（轻度提示）</summary>

**e1**

![e1 check](../../assets/screenshots/m5-02-01-nightshift-e1-check.png)

**e2**

![e2 check](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

**n1**

![n1 check](../../assets/screenshots/m5-02-03-nightshift-n1-check.png)

**n2**

![n2 check](../../assets/screenshots/m5-02-04-nightshift-n2-check.png)

**h1**

![h1 check](../../assets/screenshots/m5-02-05-nightshift-h1-check.png)

</details>

## 🏫 Maple High
| | 工单 |
|---|---|
| 🟢 e1 | "今天早上在三楼机房开机的笔记本都上不了网 …" |
| 🟢 e2 | "整个三楼都断网了：门户、互联网、教师登录都不行。…" |
| 🟡 n1 | "周末迁移服务器之后，老师们都登录不了成绩系统。…" |
| 🟡 n2 | "今天整个学校都慢得要命。…" |
| 🔴 h1 | "三楼的网课视频一直卡住。…" |

**搭建完成且正常：**

![Maple High](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

<details>
<summary>每个场景开始时 `./outage check` 显示的内容（轻度提示）</summary>

**e1**

![e1 check](../../assets/screenshots/m5-03-02-maple-e1-check.png)

**e2**

![e2 check](../../assets/screenshots/m5-03-03-maple-e2-check.png)

**n1**

![n1 check](../../assets/screenshots/m5-03-04-maple-n1-check.png)

**n2**

![n2 check](../../assets/screenshots/m5-03-05-maple-n2-check.png)

**h1**

![h1 check](../../assets/screenshots/m5-03-06-maple-h1-check.png)

</details>

## 🖥 CloudNine Hosting
| | 工单 |
|---|---|
| 🟢 e1 | "网络团队昨晚清理旧的访问规则后，客户在每个页面都看到数据库错误 …" |
| 🟢 e2 | "今天早上负载均衡器更新后，商店每个页面都显示 502 错误页。…" |
| 🟡 n1 | "商店大约每刷新两次就失败一次 …" |
| 🟡 n2 | "edge1 从 09:00 开始计划维护 …… 从那以后客户完全打不开商店。…" |
| 🔴 h1 | "先是商店出现数据库错误，接着商店服务器 1 不再响应，现在什么都不行了。…" |

## 固定部分与随机部分

| 部分 | 固定 / 随机 |
|---|---|
| 公司结构 | 固定 |
| 故障类型 | 固定 |
| IP 网段、主机名、故障位置 | 随机 (由种子决定) |
