[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 02 · 使い方

> 🚧 *予定* と書かれたコマンドは v0.1 の開発中に追加されます。すべてのコマンドはリポジトリのフォルダ(`~/OUTAGE-Bench`)で **1行ずつ** 実行してください。

## 今使えるもの — `outage` コマンド

| コマンド | 内容 |
|---|---|
| `./outage list` | 会社とシナリオの一覧 (チケットだけ表示し、原因は隠す) |
| `./outage lab up [company]` | 仮想の会社を作り、正常になるまで待つ |
| `./outage lab down` · `lab reset` · `lab status` | 削除 · きれいに作り直す · 状態を見る |
| `./outage play <company> --level easy\|normal\|hard` | 会社を初期化し、その難易度の障害を入れてチケットを表示 |
| `./outage play <company> --scenario e1 --seed 42` | 決まったシナリオを1つプレイ。同じシードなら同じゲーム |
| `./outage check` | 採点係に復旧したか確認 (まだ赤いチェック名を表示) |
| `./outage hint` | 次のヒントを見る (1つ −150点) |
| `./outage giveup` | ゲームを終えて原因を見る |
| `./outage report` | 最後に終わったゲームのポストモーテムを見る |
| `./outage shell <node>` | ノードでシェルを開く (pc1, gw, sw, web, dns, db) |
| `./outage run <node> <コマンド>` | ノードでコマンドを1つ実行 (記録される) |
| `./outage status` | 現在のゲームを見る |
| `./outage model add` · `model list` · `model remove --name <名前>` | ウィザードで AI モデルを追加(コーディング不要)、一覧、削除 |
| `./outage bench --pick` | 最大10個のモデルを選んでプレイさせる |
| `./outage bench --model <名前> --scenario e1 --seeds 1,2,3` | 選んだモデル、シナリオ、シードで実行 |
| `./outage mcp` | 外部エージェント向けに4つのツールを MCP で提供 |
| `./outage web` | Web 画面: モデル、実行、結果、提出 (VM を動かしている PC から開くには `--host 0.0.0.0`) |
| `./outage submit` | 終わったゲームをリーダーボード提出用にまとめる (`--list` で先に確認) |

### 採点

| ルール | 値 |
|---|---|
| 開始 | 1000点 |
| 減点なしの時間 | 🟢 easy 5分 · 🟡 normal 10分 · 🔴 hard 15分 |
| その後 | 2秒ごとに −1点 |
| ヒント1つ | −150点 |
| 危険なコマンド1つ | −100点 |
| ランク | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D それ未満 · F ギブアップ |

ゲーム中にラボを作り直すと(`lab up` / `lab reset`)、その回は無効です。

`./outage shell` や `./outage run` で実行したコマンドはポストモーテムのタイムラインに記録されます。ゲームごとにシードで IP 帯とドメインが変わります。同じゲームをやり直すには `--seed` を使ってください。

## ゲームの画面

チケットが届き、`./outage check` がまだ赤い項目を表示します：

![ゲームの画面](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

すべてのチェックが緑になると — 時間、ヒント、点数：

![RECOVERED](../../assets/screenshots/m1-01-07-recovered-score.png)

## ラボの基本 (v0.0)

| コマンド | 内容 |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | Docker と containerlab をインストール |
| `bash lab/02-smoke-test/deploy.sh` | 仮想ルーター2台を起動 |
| `bash lab/02-smoke-test/verify.sh` | ラボを確認 (期待値 PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | ラボを削除 |
| `bash lab/03-first-outage/break.sh` | 練習用の障害を開始 |
| `bash lab/03-first-outage/check.sh` | 復旧を確認し、かかった時間を表示 |

## 予定 (v0.1)

| コマンド | 内容 |
|---|---|
| `outage play --random` | ランダム出動: どの会社のどの障害か分からないまま開始 |
