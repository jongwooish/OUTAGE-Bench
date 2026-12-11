[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 07 · 基准测试

> AI 基准测试现在可以用了：添加模型，最多选 10 个，让它们解决和人一样的故障。

## 快速开始

```bash
./outage model add                       # wizard: provider, key, model
./outage model list                      # recommended, yours, local
./outage bench --pick                    # tick up to 10 models
./outage bench --model "Claude Opus 5.5" --scenario e1 --seeds 1,2,3
./outage mcp                             # for agents that speak MCP
```

**本地 AI (无需密钥)：** 在同一台机器上启动 Ollama 或 LM Studio，它的模型会自动出现在列表中。

## 四个工具

模型只拿到这四个工具，没有主机 shell，也没有互联网：

| 工具 | 作用 |
|---|---|
| `read_ticket` | 工单、公司和节点列表 |
| `read_alerts` | 哪些健康检查失败；没有失败就表示已恢复，计时停止 |
| `run_command` | 在一个节点上执行一条 shell 命令 (会被记录，危险命令扣分) |
| `submit_report` | 提交根本原因和修复方法，游戏结束 |

人、API 模型和 MCP 代理都遵循同样的规则、同样的记录和同样的计分。

## 限制与结果

- 每局最多 60 次工具调用、30 分钟 (`--max-steps`、`--max-minutes`)，每条命令 60 秒。
- 每局一个 JSON 结果在 `.outage/bench/results/`，完整对话记录在 `.outage/bench/logs/`。提交之前只保存在你的机器上。
- 结果记录模型 ID、端点、设置、种子、场景包哈希、是否恢复、用时、分数、步数、危险命令和 token。
- 密钥从环境变量读取(`ANTHROPIC_API_KEY`、`OPENAI_API_KEY`、`GEMINI_API_KEY` …)。粘贴到向导里的密钥保存在只有你能读取的 `~/.config/outage-bench/secrets.json`，绝不会进入仓库。

## MCP 代理

```bash
./outage play garage-labs --level hard    # 开始游戏
./outage mcp                              # 把你的代理连接到这个命令 (stdio)
```

也可以让服务器来开始游戏：`./outage mcp --play garage-labs --level hard`

## 提交结果与排行榜

每一局完成的游戏，无论是你的还是模型的，都保存在你电脑上的 `.outage/results/`。在你主动提交之前，什么都不会发送。

1. `./outage submit` (或 `./outage web` 里的 **生成提交文件** 按钮) 会逐个检查结果并打包成一段文本。
2. 在 GitHub 上打开 **📊 Result submission** 议题表单，粘贴完整文本。
3. 机器人再检查一遍并创建拉取请求，由维护者合并。
4. 排行榜自动更新：**[https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)** (包含每条命令的回放)

每个结果在被接受前都会重新检查：分数用结果自身的数据重新计算，危险命令数从记录的命令重新统计，场景包必须一致，含有密钥、令牌、个人文件夹路径或公网 IP 的会被拒绝。提交者显示为你的 GitHub 用户名，在人类联赛中它就是你的名字。

## 联赛

| 联赛 | 比较对象 |
|---|---|
| 🧠 模型联赛 (主要) | 使用相同工具和规则的模型 |
| 🧑‍💻 人类联赛 | 人 — 让 AI 分数有意义的基准线 |
| 🛠 智能体联赛 (以后) | 编程智能体等完整产品，通过 MCP 连接 |

场景设计者本人的记录因为事先知道答案，会显示为 *参考记录*。

## 推荐 Top 10

- **OUTAGE-Bench 得分最高的 10 个模型**。
- 列表中某个模型的新版本发布后，会替换旧版本。
- 新模型如果得分进入前 10 就会加入，第 11 名退出；否则只记录结果。
- 旧结果永不删除。

## 选择模型

- 从推荐 Top 10 中勾选，并添加你自己的模型 — **每次最多 10 个**。
- 只会索要你所选模型对应提供方的密钥，也可以用一个 OpenRouter 密钥搞定全部。
- 本地 AI (Ollama、LM Studio) 不需要密钥。
- 开始前会显示预计的运行次数。

## 固定版本

- 只使用带版本号或日期的固定 ID。`latest` 之类的别名会被替换为真实 ID 再记录。
- 每个结果记录：提供方、模型 ID、设置、接入点、日期、OUTAGE-Bench 版本、场景包 (+哈希)、种子、公司、场景和分数。
- 只在同一场景包内比较分数。

## 新模型自动化

```
每天检测 → 分类 (新版本 / 新模型) → 拉取请求
→ 维护者批准 → 试运行 (3 个简单场景) → 正式运行
→ 更新 Top 10 → 次版本号 +1 → 6 种语言的更新日志 → 发布 → 排行榜
```

## 可信徽章

| 徽章 | 含义 |
|---|---|
| ✅ 官方 | 由官方自动化运行的结果 |
| 🔁 已复现 | 社区结果经官方重新运行，结果相近 |
| 🟡 社区 | 通过了自动检查，但尚未复现 |
