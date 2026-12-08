[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [Français](README.fr.md) | [Español](README.es.md)

# 09 · 参考

> 场景文件是 TOML，一个故障一个文件，位于 `data/scenarios/<公司>/<id>.toml`。请从 `examples/custom-scenario/x1.toml` 开始。

## 场景文件

```toml
id = "e1"                      # = file name; neutral ids (e1, n1, h1)
company = "garage-labs"
difficulty = "easy"            # easy | normal | hard
ticket = "Our website is down and customers are calling."
hints = ["vague ...", "closer ...", "precise ..."]
rootcause = "..."              # shown in the postmortem
fix = "..."
prevention = "..."
risky_actions = ["rm -rf", "reboot"]
break_wait = 2                 # optional
grace = 300                    # optional

[[check]]                      # optional, extra
name = "the home page shows the real site"
node = "pc1"
run = "curl -s --max-time 5 http://web.$domain/"
contains = "Everything is fine."

[[inject]]                     # hidden
node = "web"
type = "exec"                  # exec | ns
run = "nginx -s stop"
```

| 字段 | 必填 | 含义 |
|---|---|---|
| `id` | ✅ | 必须与文件名一致；使用中性名称，列表里看不出原因 |
| `company` | ✅ | `companies/` 中的文件夹名 |
| `difficulty` | ✅ | `easy` · `normal` · `hard` |
| `ticket` | ✅ | 用户说的话，不写原因和工具名 |
| `hints` | ✅ | 从模糊到精确，至少 3 条 (每条 −150 分) |
| `rootcause` · `fix` · `prevention` | ✅ | 事后复盘内容 |
| `risky_actions` | | 玩家执行时每次扣 100 分的字符串 |
| `break_wait` | | 注入故障后等待的秒数 (默认 2) |
| `grace` | | 免扣分时间(秒) (默认: easy 300, normal 600, hard 900) |
| `[[check]]` | | 公司健康检查之外的附加检查。`expect` = 输出完全一致，`contains` = 包含，都不写则看退出码 0 |
| `[[inject]]` | ✅ | 破坏公司的命令。`exec` 在容器内运行，`ns` 在主机上以节点的网络命名空间运行 |

**TOML 陷阱：** 所有顶层键都必须写在第一个 `[[check]]` 或 `[[inject]]` **之前**，否则会被归入那个表。

### 变量与种子

文本或命令中的 `$名字` 会用公司的值填充：`$web_ip`、`$db_ip`、`$dns_ip`、`$gw_server`、`$server_net`、`$office_net`、`$domain` … 每局游戏的种子会选择不同的地址段和域名，所以 **绝对不要写固定地址**。要写 `$` 本身请用 `$$`。命令中的 shell 变量(如 `$i`)会原样保留。

```bash
./outage play garage-labs --scenario e1 --seed 42   # 相同种子得到相同的游戏
```

### 检查你的场景

```bash
python3 tools/check_scenarios.py data/scenarios/garage-labs/e3.toml
```

它会找出缺少的字段、被表吞掉的键、未知的 `$变量`、不存在的节点，以及说出原因的工单。CI 每次 push 都会运行它。

### 难度规则

1. 一条命令绝对解决不了。
2. 症状和原因在不同的地方。
3. 故障是叠加的：修好一个才会看到下一个。
4. 工单里可能混有并不是问题的内容。
5. 隐藏检查防止走捷径(假页面、绕行路径)。

## 版本规则

| 版本 | 时机 | 负责人 |
|---|---|---|
| `v0.1` | 包含所有功能的首个版本 | 维护者 |
| `v0.1.x` | 小修复 | 维护者 |
| `v0.2+` | Top 10 中的模型变更 | **自动** (批准后) |
| `v0.2+` | 重大变更 (功能、公司、赛季) | 维护者 |

没有按版本划分的文件夹。每个版本就是一个标签和一个 GitHub Release。

## 仓库结构

| 路径 | 内容 |
|---|---|
| `lab/` | 宿主机设置和实验环境脚本 |
| `docs/` | 文档 (6 种语言) |
| `outage` · `engine/` | `outage` 命令及其引擎 (仅用 Python 标准库) |
| `companies/` | 虚拟公司：拓扑、配置模板、健康检查 |
| `data/scenarios/` | 场景 (每个一个 TOML 文件) |
| `examples/custom-scenario/` | 可复制的带注释的场景 |
| `tests/` | 引擎测试 (无需 Docker) |
| `tools/` | 仓库检查 (隐私、文档、场景) |
| `CHANGELOG/` | 更新日志 (6 种语言) |
| `.github/` | Issue 表单、Issue 指南、工作流 |
