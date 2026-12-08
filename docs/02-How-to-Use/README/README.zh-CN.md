[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 02 · 使用方法

> 🚧 标记为 *计划* 的命令将在 v0.1 开发期间加入。

## 现在可用

| 命令 | 作用 |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | 安装 Docker 和 containerlab |
| `bash lab/02-smoke-test/deploy.sh` | 启动两台虚拟路由器 |
| `bash lab/02-smoke-test/verify.sh` | 检查实验环境 (预期 PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | 删除实验环境 |
| `bash lab/03-first-outage/break.sh` | 开始练习故障 |
| `bash lab/03-first-outage/check.sh` | 检查修复结果并显示用时 |

## 计划 (v0.1)

| 命令 | 作用 |
|---|---|
| `outage lab up <公司>` | 启动一家虚拟公司 |
| `outage play <公司> --level easy` | 进行一个场景 |
| `outage play --random` | 随机出警：不知道是哪家公司、什么故障就开始 |
| `outage hint` | 显示下一条提示 (扣分) |
| `outage check` | 让评分器检查是否已修复 |
| `outage report` | 显示复盘报告 |
| `outage model add` | 用向导添加 AI 模型 (无需编程) |
| `outage bench --pick` | 选择最多 10 个模型并运行基准测试 |
| `outage web` | 在浏览器中打开网页界面 |
