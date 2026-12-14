<div align="center">

# 🚨 OUTAGE-Bench

### 午前3時、ポケベルが鳴り響く。先に直すのは誰か？

**インフラ障害対応シミュレーターであり AI ベンチマーク。** 仮想会社を作り、わざと何かを壊し、人と AI モデルに同じルールで直してもらいます。

[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

![Status](https://img.shields.io/badge/release-v0.1-brightgreen?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-stdlib%20only-3776AB?style=for-the-badge&logo=python&logoColor=white) ![containerlab](https://img.shields.io/badge/containerlab-labs-0B7DBE?style=for-the-badge) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Debian](https://img.shields.io/badge/Debian-13-A81D33?style=for-the-badge&logo=debian&logoColor=white) ![VMware](https://img.shields.io/badge/Tested%20on-VMware%20Workstation-607078?style=for-the-badge&logo=vmware&logoColor=white) ![Languages](https://img.shields.io/badge/docs-6%20languages-8A2BE2?style=for-the-badge) [![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](../LICENSE)

[🏆 リーダーボード](https://jongwooish.github.io/OUTAGE-Bench/) · [🌐 Codespaces](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1) · [📖 ステップ・バイ・ステップ](../docs/10-Step-by-Step/README/README.ja.md) · [ドキュメント](#-ドキュメント) · [変更履歴](../CHANGELOG/README/README.ja.md) · [問題を報告](https://github.com/jongwooish/OUTAGE-Bench/issues/new/choose)

</div>

<p align="center"><img src="../docs/assets/demo.gif" alt="OUTAGE-Bench の 1 ゲーム：チケット、確認、修正、RECOVERED" width="760"></p>

> 🎉 **v0.1 — 最初のリリース。**
> 4 社と難しいシナリオ 20 個、同じルールで競う人と AI モデル、リプレイ付きのリーダーボード — VMware でも、ブラウザ（Codespaces）でも、Windows アプリでも。CloudNine Hosting は新しく、まだ 🧪 テスト中です。

## 目次

- [始め方を選ぶ](#-始め方を選ぶ)
- [仕組み](#-仕組み)
- [主要コンポーネント](#-主要コンポーネント)
- [4 つの仮想会社](#-4-つの仮想会社)
- [採点](#-採点)
- [AI モデル](#-ai-モデル)
- [クイックスタート](#-クイックスタート)
- [リーダーボードに提出](#-リーダーボードに提出)
- [ドキュメント](#-ドキュメント)
- [プロジェクト構成](#-プロジェクト構成)
- [ロードマップ](#-ロードマップ)
- [安全性](#-安全性)
- [Issue の書き方](#-issue-の書き方)
- [コントリビュート](#-コントリビュート)
- [引用](#-引用)
- [ライセンスと作者](#-ライセンスと作者)

---

## 🧭 始め方を選ぶ

| やりたいこと | ここから | 必要なもの |
|---|---|---|
| **ゼロから、ゆっくり全部セットアップ** | [📖 10 · ステップ・バイ・ステップ](../docs/10-Step-by-Step/README/README.ja.md) | RAM 16 GB の PC、VMware Workstation |
| タイマー付きで自分で障害を直す | [クイックスタート](#-クイックスタート) → [02 使い方](../docs/02-How-to-Use/README/README.ja.md) | Debian 13 VM |
| AI モデルに解かせる（無料のローカル AI も） | [07 ベンチマーク](../docs/07-Bench/README/README.ja.md) | VM、Ollama または API キー |
| 自分のエージェントをつなぐ | [07 ベンチマーク → MCP](../docs/07-Bench/README/README.ja.md) | MCP 対応のエージェント |
| 結果だけ見る | [🏆 リーダーボード](https://jongwooish.github.io/OUTAGE-Bench/) | ブラウザ |
| ブラウザ、または Windows アプリで遊ぶ | [🌐 / 🪟 11 · ブラウザと Windows](../docs/11-Browser-and-Windows/README/README.ja.md) | GitHub アカウント、または Windows 10/11 |

## 🔄 仕組み

```
 ① 仮想会社       ルーター、スイッチ、Web、DNS、DB ... (containerlab)
 ② シナリオ       何を壊し、どう確認するか (障害 1 つ = TOML 1 つ)
 ③ エンジン       リセット → 障害注入 → タイマー開始
 ④ チケット       「ホームページが開きません」 ← 参加者が受け取るのはこれだけ
 ⑤ 参加者         人 (シェル) または AI (ツール 4 つ、MCP)
 ⑥ チェッカー     本当に直った？ → タイマー停止
 ⑦ 結果           得点、ランク、ポストモーテム → リーダーボード
```

| 正常に起動したラボ | Web 画面 |
|---|---|
| ![正常に起動したラボ](../docs/assets/screenshots/m5-01-01-nightshift-lab-up.png) | ![Web 画面](../docs/assets/screenshots/m4-01-01-web-screen.png) |

## 🧩 主要コンポーネント

| コンポーネント | 内容 | 場所 |
|---|---|---|
| **仮想会社** | 本物のソフトウェアで作った containerlab トポロジー：FRR ルーター、スイッチ、nginx、BIND9、PostgreSQL、オフィス PC | [`companies/`](../companies) |
| **シナリオ** | 障害 1 つ = TOML ファイル 1 つ：チケット、障害、隠れたチェック、ヒント、答え、シードで変わるアドレス | [`data/scenarios/`](../data/scenarios) |
| **エンジン** | `outage` コマンド：構築、破壊、計時、確認、採点、記録、ポストモーテム | [`engine/`](../engine) |
| **ベンチハーネス** | AI 用の同じゲーム：ツール 4 つ、エージェントループ、モデル接続、1 回最大 10 モデル、MCP サーバー | [`bench/`](../bench) |
| **Web 画面** | `./outage web`：モデル、実行、結果、提出をブラウザで | [`bench/web_ui/`](../bench/web_ui) |
| **リーダーボード** | チェック済みの結果を自動で再構築し、全コマンドのリプレイ付きで公開 | [`data/results/`](../data/results) · [`site/`](../site) |
| **練習ラボ** | ホストのセットアップ、ルーター 2 台のスモークテスト、最初の練習障害 | [`lab/`](../lab) |

## 🏢 4 つの仮想会社

| 会社 | 規模 | テーマ | 状態 |
|---|---|---|---|
| 🏠 Garage Labs | 小さなスタートアップ | サーバーとサービス | ✅ プレイ可能 |
| 🏢 Nightshift Corp. | 本社 + 支社 | ルーティングとスイッチング | ✅ プレイ可能 |
| 🏫 Maple High | 学校 | DHCP、VLAN、ディレクトリ | ✅ プレイ可能 |
| 🖥 CloudNine Hosting | データセンター | 冗長化と連鎖障害 | 🧪 テスト中 |

会社ごとにシナリオ 5 つ（easy 2、normal 2、hard 1）、**合計 20**。会社の構成は固定で、IP 範囲・ホスト名・正確な障害箇所などの詳細は **シード** で変わるため、答えを暗記できません。

## 📊 採点

| ルール | 値 |
|---|---|
| 開始 | 1000 点 |
| 無料時間 | 🟢 easy 5 分 · 🟡 normal 10 分 · 🔴 hard 15 分 |
| 無料時間の後 | 2 秒ごとに −1 点 |
| ヒント 1 つ | −150 点 |
| 危険なコマンド 1 つ | −100 点 |
| ランク | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D それ未満 · F 降参 |

障害を直しても別の何かを壊したなら、きれいな勝ちではありません。OUTAGE-Bench は「直したけど危なっかしい」を見逃しません。

## 🤖 AI モデル

- **おすすめ Top 10：** OUTAGE-Bench 自体のスコアが高い 10 モデル。新しいモデルやバージョンが出ると更新されます。
- **自分のモデルを持ち込む：** ウィザードや Web 画面でどんなモデルでも追加できます。コーディング不要。ローカルモデル（Ollama、LM Studio）は自動で検出され、費用はかかりません。
- 1 回に **最大 10 モデル** を選んで並べて比較できます。
- すべての結果に **固定された正確なモデル ID**、設定、日付、シナリオパックのバージョンが記録されます。`latest` のような別名は使いません。

## 🚀 クイックスタート

Debian 13 の VM（4 vCPU、RAM 8 GB、ディスク 60 GB 以上）が必要です。VMware や Debian が初めてなら、代わりに **[10 · ステップ・バイ・ステップ](../docs/10-Step-by-Step/README/README.ja.md)** に従ってください。

コマンドは **1 行ずつ** 実行します。

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab、その後ログアウトして再ログイン
./outage lab up garage-labs            # 期待: Health 4/4
./outage play garage-labs --level easy # チケット到着、時計スタート
./outage check                         # まだ赤い項目は？
./outage shell pc1                     # 調べて直す
./outage report                        # ポストモーテム
```

同じ障害を無料のローカル AI に解かせる：

```bash
./outage model list                    # Ollama のモデルが自動で表示されます
./outage bench --pick                  # 最大 10 モデルを選ぶ
./outage web --host 0.0.0.0            # またはすべてブラウザで
```

## 🏆 リーダーボードに提出

1. `./outage submit` が終わったゲーム（あなたのものとモデルのもの）を 1 つのテキストにまとめます。それまで何も PC の外に出ません。
2. それを **📊 Result submission** の Issue フォームに貼り付けます。
3. ボットが得点、記録されたコマンド、シナリオパックを再確認し、キーや個人情報を拒否し、プルリクエストを作ります。
4. マージ後、結果がリプレイ付きで **[リーダーボード](https://jongwooish.github.io/OUTAGE-Bench/)** に表示されます。

| バッジ | 意味 |
|---|---|
| ✅ 公式 | 公式の自動化で実行 |
| 🔁 再現済み | コミュニティの結果を公式に再実行し、近い結果が出た |
| 🟡 コミュニティ | 自動チェックに合格 |
| 📐 参考 | シナリオ設計者自身のゲーム（順位なし） |

## 📚 ドキュメント

| ドキュメント | 内容 |
|---|---|
| [01 · はじめに](../docs/01-Get-Started/README/README.ja.md) | 必要なものと今できること |
| [02 · 使い方](../docs/02-How-to-Use/README/README.ja.md) | すべての `outage` コマンドと採点ルール |
| [03 · シナリオガイド](../docs/03-Scenario-Guide/README/README.ja.md) | 会社、シナリオ、難易度 |
| [04 · コンセプト](../docs/04-Concepts/README/README.ja.md) | プロジェクトの考え方 |
| [05 · アーキテクチャ](../docs/05-Architecture/README/README.ja.md) | エンジン、チェッカー、ベンチのつながり |
| [06 · Configuration](../docs/06-Configuration/README/README.ja.md) | 短いセットアップリファレンス |
| [07 · ベンチマーク](../docs/07-Bench/README/README.ja.md) | AI モデル、4 つのツール、MCP、提出、リーグ |
| [08 · トラブルシューティング](../docs/08-Troubleshooting/README/README.ja.md) | 作りながら実際に出会った問題 |
| [09 · リファレンス](../docs/09-Reference/README/README.ja.md) | ファイル、形式、設定 |
| [10 · ステップ・バイ・ステップ](../docs/10-Step-by-Step/README/README.ja.md) | **空の PC からリーダーボードまで、VMware でゆっくり** |
| [11 · ブラウザと Windows](../docs/11-Browser-and-Windows/README/README.ja.md) | **GitHub Codespaces、Windows アプリ、公式実行** |
| [変更履歴](../CHANGELOG/README/README.ja.md) | 何が変わったか |

## 🗂 プロジェクト構成

```text
OUTAGE-Bench/
├── outage            ← 実行するコマンド
├── engine/           ← ゲームエンジン：ラボ、シナリオ、タイマー、チェッカー、得点、記録、ポストモーテム、結果
├── bench/            ← AI ベンチ：ツール 4 つ、エージェントループ、プロバイダー、モデルウィザード、MCP サーバー、Web 画面
├── companies/        ← 仮想会社 (containerlab トポロジーと設定)
├── data/
│   ├── scenarios/    ← 障害 1 つ = TOML ファイル 1 つ
│   └── results/      ← 受理されたリーダーボードの結果 (公式、コミュニティ、人)
├── site/             ← リーダーボードとリプレイのページ (GitHub Pages)
├── lab/              ← ホストのセットアップ、スモークテスト、最初の練習障害
├── windows/              ← Windows アプリ（PowerShell ランチャー、リリース時に .exe に）
├── .devcontainer/        ← ブラウザ版（GitHub Codespaces）
├── examples/         ← 自分のシナリオの書き方
├── tools/            ← チェッカーとビルダー：ドキュメント、シナリオ、プライバシー、結果、サイト
├── tests/            ← 単体テスト (標準ライブラリのみ)
├── docs/             ← 6 言語のドキュメント
├── CHANGELOG/        ← 6 言語の変更履歴
└── .github/          ← Issue フォーム、Issue ガイド、CI、提出ボット、Pages
```

## 🗺 ロードマップ

| 段階 | 内容 | 状態 |
|---|---|---|
| M0 | リポジトリの骨組み、ラボの基礎 | ✅ 完了 |
| M1 | ラボエンジン + Garage Labs + 人用 CLI | ✅ 完了 |
| M2 | シナリオ形式、シード、採点、ポストモーテム + シナリオ 5 つ | ✅ 完了 |
| M3 | AI 接続 (MCP)、セットアップウィザード、ローカル AI 検出、最大 10 選択 | ✅ 完了 |
| M4 | Web 画面、結果提出、リーダーボード、リプレイビューアー | ✅ 完了 |
| M5 | 残り 3 社 + シナリオ 15 + 本物のアラート | ✅ 完了 |
| M6 | 新モデルの自動化、ブラウザ版・Windows 版、最初の公式実行 → **v0.1 リリース** | ✅ 完了 |

バージョンは **GitHub Releases のみ** で区別します（バージョン別フォルダーなし）：`v0.1` 最初のリリース · `v0.1.x` 小さな修正 · `v0.2`、`v0.3` … モデル変更（**自動**）または大きな変更。

## 🛡 安全性

AI 参加者は **隔離された仮想会社の中でだけ** コマンドを実行します。ラボはホストとインターネットから切り離され、コマンドの範囲・時間・回数も制限されます。API キーはあなたのマシンにだけあり、結果には決して記録されません。

## 📝 Issue の書き方

バグを見つけた、シナリオのアイデアがある、テストしてほしいモデルがある？ Issue を作ってください。6 言語のどれでもかまいません。

**1. まず検索。** [既存の Issue](https://github.com/jongwooish/OUTAGE-Bench/issues) と [08 トラブルシューティング](../docs/08-Troubleshooting/README/README.ja.md) を確認してください。

**2. 正しいフォームを選ぶ。** **Issues → New issue** で次から選びます：

| フォーム | いつ |
|---|---|
| 🐞 Bug report | ドキュメントどおりに動かない |
| 🧩 Scenario idea | 障害シナリオを提案したい |
| 🤖 Model test request | テストしてほしいモデルがあるが自分では動かせない |
| 📊 Result submission | ベンチマーク結果をリーダーボードに載せたい |
| 🧑‍💻 Human record | 自分の記録を人のリーグに載せたい |

**3. わかりやすいタイトル。** `[領域] 何が起きたか` — 例：`[lab/02-smoke-test] verify.sh で OSPF が Full にならない`

**4. 再現に必要な情報**（バグの場合）：
- 実行したコマンドとエラーメッセージ **全文**（スクリーンショットだけでなくテキストもコピー）
- 本来どうなると思ったか
- 環境：

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. 役立つならスクリーンショットを添付。** 個人情報は先にぼかしてください。**6. 1 つの Issue に 1 つの問題。**

> ⚠️ API キー、パスワード、トークン、自分のネットワークの実際の IP は **絶対に貼らないでください。** `10.0.12.1` のようなラボのアドレスは問題ありません。
> セキュリティの問題は公開 Issue にせず、[SECURITY.md](../.github/SECURITY.md) を見てください。

詳しくは：[Issue ガイド](../.github/issue-guide/README/README.ja.md)

## 🤝 コントリビュート

- **シナリオのアイデア** — 🧩 *Scenario idea* フォームを使うか、[`examples/custom-scenario`](../examples/custom-scenario) を見て自分で書き、`python3 tools/check_scenarios.py` で確認します。
- **翻訳** — すべてのドキュメントは 6 言語あります。修正を歓迎します。
- **コード** — Python 標準ライブラリのみ。プルリクエストの前に `python3 -m unittest`、`python3 tools/check_docs.py`、`python3 tools/privacy_check.py` を実行してください。[CONTRIBUTING.md](../.github/CONTRIBUTING.md) を参照。

## 📑 引用

論文やレポートで OUTAGE-Bench を使う場合：

```bibtex
@software{outage_bench,
  author = {Yun, Jongwoo},
  title  = {OUTAGE-Bench: an infrastructure outage simulator and AI benchmark},
  year   = {2026},
  url    = {https://github.com/jongwooish/OUTAGE-Bench}
}
```

## 📄 ライセンスと作者

- コードとドキュメント：[MIT License](../LICENSE) © 2026 Jongwoo Yun。
- [containerlab](https://containerlab.dev)、[FRR](https://frrouting.org)、nginx、BIND9、PostgreSQL の上に作られています。それぞれ独自のライセンスに従います。

**Jongwoo Yun** — [@jongwooish](https://github.com/jongwooish) · シナリオ設計：2026 年 韓国 京畿道技能競技大会 IT ネットワークシステム職種 金メダリスト。
ほかのプロジェクト：[Kubernetes: ONCE UPON AN ESCAPE](https://github.com/jongwooish/Kubernetes-ONCE-UPON-AN-ESCAPE)、[SteamOS-Unattended](https://github.com/jongwooish/SteamOS-Unattended)、[Claude-Squeeze](https://github.com/jongwooish/Claude-Squeeze)。
