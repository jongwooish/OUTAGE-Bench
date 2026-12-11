[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 🚨 OUTAGE-Bench

### 午前3時、ポケベルが鳴り響く。先に直すのは誰か？

> 🚧 **開発中 — v0.1 を準備しています。**
> 今は Garage Labs (難しいシナリオ5つ) を自分で解き、AI モデルに同じ障害を解かせ、結果をリーダーボードに提出できます。下の **クイックスタート** をご覧ください。

🏆 **リーダーボード:** [https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)

**OUTAGE-Bench** は **インフラ障害対応シミュレーター兼 AI ベンチマーク** です。
仮想の会社ネットワークを作り、**わざと障害を起こし**、人と AI モデルが同じ条件で復旧に挑みます。

- 🧑‍💻 **人にとって:** オンコールの練習場 — タイマー、スコア、ランク、自動ポストモーテム
- 🤖 **AI にとって:** 試験 — すべてのモデルに同じチケット、同じツール、同じ採点者、そして公開リーダーボード

## 🧭 仕組み

```
 ① 仮想の会社     ルーター、スイッチ、Web、DNS、DB ... (containerlab)
 ② シナリオ       何を壊し、どう確認するか (障害1つ = YAML 1つ)
 ③ エンジン       リセット → 障害を注入 → タイマー開始
 ④ チケット       「Webサイトが開きません」 ← 参加者に渡されるのはこれだけ
 ⑤ 参加者         人 (SSH) または AI (MCP ツール4つ)
 ⑥ 採点者         本当に直ったか？ → タイマー停止
 ⑦ 結果           スコア、ランク、ポストモーテム → リーダーボード
```

## 🏢 4つの会社

| 会社 | 規模 | テーマ |
|---|---|---|
| 🏠 Garage Labs | 小さなスタートアップ | サーバーとサービス |
| 🏢 Nightshift Corp. | 本社 + 支社 | ルーティングとスイッチング |
| 🏫 Maple High | 学校 | DHCP、VLAN、ディレクトリ |
| 🖥 CloudNine Hosting | データセンター | 冗長化と連鎖障害 |

会社ごとにシナリオ5つ (易2、普通2、難1)、**合計20個**。会社の構成は固定で、IP 帯・ホスト名・障害の正確な場所などの詳細は **シード** によって変わるため、答えを暗記できません。

## 📊 採点

✅ 復旧 · ⏱ 時間 · 🔍 コマンド数 · ⚠️ **危険な操作** (減点) · 🧠 原因の正確さ · 💰 シナリオあたりのコスト (AI)

障害を直す途中で別のものを壊したら、きれいな勝利ではありません。OUTAGE-Bench は「直したけれど危なかった」を見逃しません。

## 🤖 AI モデル

- **おすすめ Top 10:** OUTAGE-Bench 自身のスコア上位10モデル。新しいモデルやバージョンが出ると自動で更新されます。
- **自分のモデルを追加:** ウィザードや Web 画面でどんなモデルでも追加できます。コーディング不要。ローカル AI (Ollama、LM Studio) は自動で検出されます。
- 1回の実行で **最大10モデル** を選んで並べて比較できます。
- すべての結果に **固定された正確なモデル ID**、設定、日付、シナリオパックのバージョンが記録されます。`latest` のようなエイリアスは使いません。

## 🚀 クイックスタート (今すぐ可能)

VMware Workstation と Debian 13 の VM (4 vCPU、8 GB RAM、60 GB ディスク以上) が必要です。

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab
# 一度ログアウトして再ログインしてから:
bash lab/02-smoke-test/deploy.sh        # 仮想ルーター2台
bash lab/02-smoke-test/verify.sh        # 期待値: PASS 6 / FAIL 0
bash lab/03-first-outage/break.sh       # 最初の障害
```

次に最初の仮想の会社を作ってプレイします。

```bash
./outage lab up garage-labs            # 期待値: Health 4/4
./outage play garage-labs --level easy # チケットが届く
./outage check                         # 直った?
```

手順ガイド: [Configuration](../docs/06-Configuration/README/README.ja.md)

## 🗺 ロードマップ

| 段階 | 内容 | 状態 |
|---|---|---|
| M0 | リポジトリの骨組み、ラボの基盤 | ✅ 完了 |
| M1 | ラボエンジン + Garage Labs + 人向け CLI | ✅ 完了 |
| M2 | シナリオ形式、シード、採点、ポストモーテム + シナリオ5つ | ✅ 完了 |
| M3 | AI 接続 (MCP)、セットアップウィザード、ローカル AI 検出、最大10個選択 | 🟢 進行中 |
| M4 | Web 画面、結果の提出、リーダーボード、リプレイビューア | 🟢 進行中 |
| M5 | 残り3社 + シナリオ15個 + 本物のアラート | ⬜ |
| M6 | 新モデルの自動化、初の公式実行 → **v0.1 リリース** | ⬜ |

## 🏷 バージョン

バージョンは **GitHub Release だけ** で区切ります (バージョンごとのフォルダーはありません)。

- `v0.1` — すべての機能を含む最初のリリース
- `v0.1.1`、`v0.1.2` … — 小さな修正
- `v0.2`、`v0.3` … — モデルの変更 (**自動**) または大きな変更

## 📚 ドキュメント

| | |
|---|---|
| [01 はじめに](../docs/01-Get-Started/README/README.ja.md) | [06 Configuration](../docs/06-Configuration/README/README.ja.md) |
| [02 使い方](../docs/02-How-to-Use/README/README.ja.md) | [07 ベンチマーク](../docs/07-Bench/README/README.ja.md) |
| [03 シナリオガイド](../docs/03-Scenario-Guide/README/README.ja.md) | [08 トラブルシューティング](../docs/08-Troubleshooting/README/README.ja.md) |
| [04 コンセプト](../docs/04-Concepts/README/README.ja.md) | [09 リファレンス](../docs/09-Reference/README/README.ja.md) |
| [05 アーキテクチャ](../docs/05-Architecture/README/README.ja.md) | [変更履歴](../CHANGELOG/README/README.ja.md) |

## 🛡 安全性

AI 参加者は **隔離された仮想の会社の中だけ** でコマンドを実行します。ラボはホストやインターネットから切り離され、コマンドの範囲・時間・回数も制限されます。

## 👤 作者

シナリオ設計: **Jongwoo Yun** — Gold Medalist, IT Network Systems, 2026 Gyeonggi Provincial Skills Competition (South Korea)
(2026年 大韓民国 京畿道 技能競技大会 ITネットワークシステム職種 金メダリスト)

## 📄 ライセンス

[MIT](../LICENSE)

## 📝 Issue の書き方

バグを見つけた、シナリオのアイデアがある、テストしてほしいモデルがある — Issue を作っていただけると大きな助けになります。

**1. まず検索する。** [既存の Issue](https://github.com/jongwooish/OUTAGE-Bench/issues) に同じ内容がないか確認してください。

**2. 合ったフォームを選ぶ。** **Issues → New issue** から1つ選びます。

| フォーム | こんなとき |
|---|---|
| 🐞 Bug report | ドキュメントどおりにしても動かないとき |
| 🧩 Scenario idea | 障害シナリオを提案したいとき |
| 🤖 Model test request | テストしたいモデルがあるが自分では実行できないとき |
| 📊 Result submission | ベンチマークの結果をリーダーボードに載せたいとき |
| 🧑‍💻 Human record | 自分の記録を人のリーグに載せたいとき |

**3. タイトルは分かりやすく。** `[領域] 何が起きたか` — 例: `[lab/02-smoke-test] verify.sh で OSPF が Full にならない`

**4. 再現に必要な情報を書く** (バグの場合):
- 実行したコマンドとエラーメッセージの **全文** (スクリーンショットだけでなくテキストもコピーしてください)
- 本来どうなると思っていたか
- 環境:

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. 役立つならスクリーンショットを添付。** 個人情報は先にぼかしてください。

**6. 1つの Issue に1つの問題。** 別々の問題が2つ → Issue も2つ。

> ⚠️ API キー、パスワード、トークン、自分のネットワークの実際の IP は **絶対に貼り付けないでください。** ラボのアドレス (例: `10.0.12.1`) は問題ありません。
> セキュリティの問題は公開 Issue にせず、[SECURITY.md](../.github/SECURITY.md) をご覧ください。

詳しくは: [Issue ガイド](../.github/issue-guide/README/README.ja.md)
