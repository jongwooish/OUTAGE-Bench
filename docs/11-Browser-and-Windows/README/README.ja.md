[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 11 · ブラウザ版と Windows 版

OUTAGE-Bench は本物の Linux サーバーを壊すので、どこかで必ず Linux が動きます。2 つの版は、その Linux をいちばん使いやすい場所に置きます。

| 版 | Linux が動く場所 | 必要なもの | 向いている用途 |
|---|---|---|---|
| 🌐 **ブラウザ** (GitHub Codespaces) | GitHub のクラウドマシン | GitHub アカウントとブラウザ | どのパソコンでも 5 分で試す |
| 🪟 **Windows アプリ** | 自分の PC の WSL 2 | Windows 10/11、仮想化オン、初回だけ管理者権限 | 自分の PC でオフラインで遊ぶ |
| 🖥 VMware（従来の方法） | 自分の PC の VM | [10 · ステップ・バイ・ステップ](../../10-Step-by-Step/README/README.ja.md) 参照 | すべてを自分で扱う、スナップショット |

ゲーム、点数、リーダーボードはどの版でも同じです。

---

## 🌐 ブラウザ版 (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1)

1. 上のボタン（README にもあります）を押して GitHub にサインインします。
2. おすすめのマシン（4 コア）のまま **Create codespace** を押します。初回は数分かかり、ブラウザの中で VS Code が開きます。
3. 下のターミナルに短い案内が出ます。1 行ずつ実行してください。

```bash
./outage lab up garage-labs
```

```bash
./outage play garage-labs --level easy
```

4. **Web 画面：** `./outage web --host 0.0.0.0` を実行し、**PORTS** タブでポート **8765** の地球アイコンを押し、ターミナルに出た `?token=...` をアドレスに付け足します。

**費用。** Codespaces の料金はこのプロジェクトではなく *あなたの* GitHub アカウントに付きます。個人アカウントには毎月の無料のコア時間とストレージがあり、使い切ると利用上限を設定しない限り翌月まで止まるだけです。休むときは codespace を停止してください（*Codespaces → … → Stop*）。4 コアのマシンは 1 時間で 4 コア時間を使います。

**制限。** Codespaces には入れ子の仮想化がありませんが、OUTAGE-Bench には不要です。VLAN を使う会社（Nightshift Corp.、Maple High）が codespace で正常に起動しない場合、クラウドマシンのカーネルにモジュールがない可能性があります。その会社は Windows アプリか VMware で遊んでください。

---

## 🪟 Windows アプリ

このアプリは小さなランチャーです。WSL 2（Windows の中の Linux）を準備し、そこに Debian、Docker、containerlab を入れ、ブラウザで Web 画面を開きます。もう一度実行すると、足りないものだけを行います。

1. 最新の [Release](https://github.com/jongwooish/OUTAGE-Bench/releases) から **OUTAGE-Bench.exe** をダウンロードします。（スクリプトがよければ `OUTAGE-Bench.ps1` もあります。中身は同じです。）
2. 同じリリースの `SHA256SUMS.txt` と照合します（PowerShell：`Get-FileHash .\OUTAGE-Bench.exe`）。
3. **初回のみ：** 右クリック → **管理者として実行**。WSL がなければインストールされ、Windows が再起動を求めます。再起動後にもう一度アプリを起動します（以降は普通のダブルクリックで十分です）。
4. Debian、Docker、containerlab のインストールを待ちます（初回は 5〜10 分）。
5. ブラウザが `http://localhost:8765/?token=...`（Web 画面）を開きます。遊んでいる間はアプリの窓を開いたままにし、閉じると止まります。

**Windows SmartScreen** が警告することがあります。アプリにコード署名がないためです。チェックサムがリリースと一致するときだけ *詳細情報 → 実行* を押してください。

**Web 画面の代わりにコマンドラインで：**

```powershell
.\OUTAGE-Bench.exe -Shell
```

OUTAGE-Bench で Linux シェルが開き、ほかのガイドの `./outage` コマンドがすべて使えます。

**始める前に：**

| 確認 | 方法 |
|---|---|
| 仮想化がオン | タスク マネージャー → パフォーマンス → CPU → *仮想化: 有効* |
| メモリ | RAM 16 GB 推奨（WSL がラボに必要な分を使います） |
| ディスク | 約 20 GB の空き |

**うまくいかないとき**

| 表示 | 対処 |
|---|---|
| "WSL is not installed yet ... Run as administrator" | アプリを一度管理者として実行し、Windows を再起動します。 |
| "Could not install Debian" | BIOS/UEFI で仮想化をオンにし、再起動してやり直します。 |
| A step failed inside Linux | `OUTAGE-Bench.exe -Shell` でメッセージを確認します。Linux 側は [08 トラブルシューティング](../../08-Troubleshooting/README/README.ja.md) を参照。 |
| ブラウザに何も出ない | 数秒待って再読み込みします。アドレスに `?token=` が必要です。 |

---

## ✅ 公式実行（メンテナー向け）

**official-bench** ワークフロー（Actions タブ → *official-bench* → *Run workflow*）は GitHub のランナーで AI モデルにシナリオを解かせ、結果を `data/results/official/` に入れるプルリクエストを作ります（リーダーボードで ✅）。

- 無料モデル：ワークフロー自身のトークンで使う GitHub Models。一覧は [`bench/official.toml`](../../../bench/official.toml) にあり、実行時に実際のカタログと照合します。
- [`bench/roster.toml`](../../../bench/roster.toml) の有料モデルは、そのキーが Actions のシークレットにあるときだけ参加します（`ANTHROPIC_API_KEY`、`OPENAI_API_KEY` など）。キーはリポジトリに入りません。
- 毎月 1 回、無料モデルで Garage Labs を自動実行します。対話記録は実行ごとに 30 日間添付されます。

詳しく：[07 ベンチマーク](../../07-Bench/README/README.ja.md) · [10 · ステップ・バイ・ステップ](../../10-Step-by-Step/README/README.ja.md)
