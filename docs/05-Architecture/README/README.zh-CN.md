[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 05 · 架构

> 🚧 面向 v0.1 的设计方案。标记为 *now* 的部分已经存在。

```
outage (CLI / 网页界面)
 ├─ lobby      为每个会话创建专属实验环境
 ├─ lab        部署、重置、删除 containerlab 拓扑                    (now: lab/)
 ├─ engine     场景 → 种子 → 注入 → 计时 → 判定 (仅用 Python 标准库)
 ├─ checker    用 docker exec 收集状态并比较                         (now: verify.sh)
 ├─ recorder   记录每条命令，去除用户名、路径和真实 IP
 ├─ reporter   生成复盘报告
 └─ web        模型选择、密钥、运行、对比、提交、回放查看器
bench/
 ├─ mcp-server AI 只能使用这 4 个工具:
 │             run_command, read_ticket, read_alerts, submit_report
 ├─ providers  OpenAI 兼容 / Anthropic / Gemini、模型列表、本地 AI 检测
 ├─ runner     模型 (最多 10 个) × 20 个场景 × 种子
 ├─ roster     推荐 Top 10
 ├─ watch      检测新模型和新版本
 └─ results    结果 JSON (永不删除)
```

## 设计原则

- **答案只在服务器上。** 故障细节、根因和种子不会展示给参赛者，无论是人还是 AI。
- **每个会话都有自己的实验环境。** 一个会话不会影响另一个会话。
- **随时可以重置。** 任何失误都可以通过重置实验环境来撤销。
- **引擎只使用 Python 标准库。** AI 部分 (`bench/`) 可以使用额外的库。

## 版本形态 (计划)

| 形态 | 内容 |
|---|---|
| 实验环境版 | Linux 虚拟机 + 安装脚本 (游玩和基准测试) |
| OVA 版 | 直接导入 VMware 的成品虚拟机 |
| 网页版 | 在浏览器中查看排行榜和回放 (仅观看) |
