[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 更新日志

所有重要变更都记录在这里。版本以 GitHub Release 的形式发布。

## [未发布]

### 新增
- 仓库骨架：README、6 种语言的文档、Issue 表单、Issue 指南
- `lab/01-host-setup`：Debian 13 宿主机设置 (Docker Engine、containerlab、FRR 镜像)
- `lab/02-smoke-test`：通过 OSPF 互联的两台 FRR 路由器和自动检查 (`verify.sh`)
- `lab/03-first-outage`：带工单、提示和答案的第一个练习故障
- CI：隐私检查 (密钥、令牌、机器特定路径)、shellcheck、YAML、文档规则
- `outage` 命令和引擎：搭建虚拟公司、注入故障、检查、提示、计分、事后复盘。
- Garage Labs (路由器、交换机、Web、DNS、数据库、办公室电脑) 及 5 个高难度场景 (easy 2, normal 2, hard 1)。
- 随种子变化的地址段和域名、按难度的免扣分时间、隐藏的场景检查。
- 命令记录器(`outage shell`、`outage run`)及危险命令 −100 分。
- `tools/check_scenarios.py` 和 `examples/custom-scenario`。
- AI 基准：四个工具、代理循环、OpenAI 兼容 / Anthropic / Gemini 连接、模型向导、本地 AI 检测、`bench --pick`(最多 10 个)、结果 JSON、MCP 服务器。
- 排行榜：统一的结果格式、`outage submit`、提交机器人 (议题 → 已检查的拉取请求)、6 种语言的 GitHub Pages 排行榜和回放、`outage web`。
- 文档：`10 · 一步一步`——用 VMware 从空电脑慢慢走到排行榜；重新组织 README (目录、核心组件、项目结构、参与贡献、引用)
- Nightshift Corp.：使用 VLAN 的总部与通过专线连接的分部 (OSPF、ISP 上联)，8 个节点，5 个场景。面向参赛者和智能体的节点说明 (`nodes.toml`)
