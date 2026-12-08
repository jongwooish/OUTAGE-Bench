[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 09 · リファレンス

> シナリオファイルは TOML で、障害1つにファイル1つです。場所は `data/scenarios/<会社>/<id>.toml`。`examples/custom-scenario/x1.toml` から始めてください。

## シナリオファイル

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

| フィールド | 必須 | 意味 |
|---|---|---|
| `id` | ✅ | ファイル名と同じ。一覧から原因が分からないよう中立的な名前 |
| `company` | ✅ | `companies/` 内のフォルダ名 |
| `difficulty` | ✅ | `easy` · `normal` · `hard` |
| `ticket` | ✅ | ユーザーの言葉。原因やツール名は書かない |
| `hints` | ✅ | あいまいなものから正確なものへ3つ以上 (1つ −150点) |
| `rootcause` · `fix` · `prevention` | ✅ | ポストモーテムの内容 |
| `risky_actions` | | プレイヤーが実行すると1つにつき100点減る文字列 |
| `break_wait` | | 障害投入後に待つ秒数 (既定 2) |
| `grace` | | 減点なしの時間(秒) (既定: easy 300, normal 600, hard 900) |
| `[[check]]` | | 会社のヘルスチェック以外の追加チェック。`expect` = 出力が完全一致、`contains` = 部分一致、どちらもなければ終了コード 0 |
| `[[inject]]` | ✅ | 会社を壊すコマンド。`exec` はコンテナ内、`ns` はホスト上でノードのネットワーク名前空間で実行 |

**TOML の落とし穴:** トップレベルのキーはすべて最初の `[[check]]` や `[[inject]]` より **前に** 書きます。後ろに書くとそのテーブルの中に入ってしまいます。

### 変数とシード

テキストやコマンドの `$名前` は会社の値で埋まります: `$web_ip`, `$db_ip`, `$dns_ip`, `$gw_server`, `$server_net`, `$office_net`, `$domain` … ゲームごとにシードが別の IP 帯とドメインを選ぶので、**固定アドレスは絶対に書かないでください。** `$` そのものは `$$`。コマンド内のシェル変数(`$i` など)はそのまま残ります。

```bash
./outage play garage-labs --scenario e1 --seed 42   # 同じシードなら同じゲーム
```

### シナリオの検査

```bash
python3 tools/check_scenarios.py data/scenarios/garage-labs/e3.toml
```

足りないフィールド、テーブルに吸い込まれたキー、未知の `$変数`、存在しないノード、原因を言ってしまうチケットを見つけます。CI が push のたびに実行します。

### 難易度のルール

1. コマンド1行では絶対に直らない。
2. 症状と原因は別の場所にある。
3. 障害が重なっている。1つ直すと次が見える。
4. チケットに問題ではない内容が混ざることがある。
5. 隠しチェックが近道(偽のページ、迂回路)を防ぐ。

## バージョンのルール

| バージョン | いつ | 誰が |
|---|---|---|
| `v0.1` | すべての機能を含む最初のリリース | 管理者 |
| `v0.1.x` | 小さな修正 | 管理者 |
| `v0.2+` | Top 10 のモデル変更 | **自動** (承認後) |
| `v0.2+` | 大きな変更 (機能、会社、シーズン) | 管理者 |

バージョンごとのフォルダーはありません。各バージョンはタグと GitHub Release です。

## リポジトリの構成

| パス | 内容 |
|---|---|
| `lab/` | ホストのセットアップとラボのスクリプト |
| `docs/` | ドキュメント (6言語) |
| `outage` · `engine/` | `outage` コマンドとエンジン (Python 標準ライブラリのみ) |
| `companies/` | 仮想の会社: トポロジー、設定テンプレート、ヘルスチェック |
| `data/scenarios/` | シナリオ (1つに TOML ファイル1つ) |
| `examples/custom-scenario/` | コピーして使える説明付きシナリオ |
| `tests/` | エンジンのテスト (Docker 不要) |
| `tools/` | リポジトリの検査 (個人情報、ドキュメント、シナリオ) |
| `CHANGELOG/` | 変更履歴 (6言語) |
| `.github/` | Issue フォーム、Issue ガイド、ワークフロー |
