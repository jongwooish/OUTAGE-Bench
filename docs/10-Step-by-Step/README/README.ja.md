[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 10 · ステップ・バイ・ステップ：空の PC からリーダーボードまで

このガイドはゆっくり進みます。VMware も Debian も初めての人を想定しています。
パートを順番に進めてください。各パートの最後に **✅ 確認** があります。確認が通るまで次に進まないでください。

| パート | やること | 時間 |
|---|---|---|
| [1](#パート-1--必要なもの) | PC を確認する | 5 分 |
| [2](#パート-2--vmware-workstation-のインストール) | VMware Workstation をインストール | 10 分 |
| [3](#パート-3--仮想マシンを作る) | 仮想マシンを作る | 10 分 |
| [4](#パート-4--debian-13-のインストール) | Debian 13 をインストール | 20 分 |
| [5](#パート-5--pc-から-ssh-で接続) | PC から SSH で接続 | 5 分 |
| [6](#パート-6--outage-bench-のインストール) | OUTAGE-Bench をインストール | 15 分 |
| [7](#パート-7--最初の障害を解く) | 最初の障害を解く | 15 分 |
| [8](#パート-8--web-画面) | PC のブラウザで Web 画面を使う | 5 分 |
| [9](#パート-9--無料のローカル-ai-に解かせる) | 無料のローカル AI に解かせる | 20 分 |
| [10](#パート-10--結果をリーダーボードに送る) | 結果をリーダーボードに送る | 5 分 |
| [11](#パート-11--止める保存する再開する) | 止める・保存する・再開する | 2 分 |

> **いちばん大事なルール：** コマンドは **1 行ずつ** 貼り付けて実行し、終わるまで（プロンプト `$` や `#` がまた出るまで）待ってください。まとめて貼り付けると行が消えることがあります。

---

## パート 1 · 必要なもの

**仕組み。** OUTAGE-Bench はコンテナで小さな *仮想会社*（ルーター、スイッチ、Web サーバー、DNS、データベース）を作り、わざと何かを壊し、あなたや AI に直してもらいます。すべて PC 上の **1 台の Linux 仮想マシン（VM）** の中で動くので、実際の PC には触れません。

```
 あなたの PC (Windows)
 └── VMware Workstation
     └── VM: Debian 13           ← すべてここで起きます
         ├── Docker + containerlab
         └── 仮想会社: pc1 · gw · sw · web · dns · db
```

| 項目 | 最小 | 推奨 |
|---|---|---|
| PC メモリ (RAM) | 16 GB | 32 GB |
| 空きディスク | 80 GB | 150 GB |
| CPU | 仮想化対応 4 コア (Intel VT-x / AMD-V) | 8 コア |
| インターネット | セットアップ中に必要 | |

**仮想化は有効ですか？** Windows で **タスク マネージャー → パフォーマンス → CPU** を開き、**仮想化: 有効** を確認します。*無効* なら PC の BIOS/UEFI で *Intel VT-x* または *SVM (AMD-V)* を有効にしてください。

✅ **確認：** タスク マネージャーに *仮想化: 有効* と表示される。

---

## パート 2 · VMware Workstation のインストール

1. Broadcom の Web サイトから Windows 用 **VMware Workstation Pro** をダウンロードします。個人利用は無料で、ダウンロードには無料の Broadcom アカウントが必要です。
2. インストーラーを実行し、既定のオプションのまま進めます。再起動を求められたら再起動します。
3. 待っている間に Debian のインストーラーも取得します。**https://www.debian.org/download** から **amd64 用 netinst ISO**（`debian-13.x.x-amd64-netinst.iso`、約 700 MB）をダウンロードします。

✅ **確認：** VMware Workstation が起動し、*ダウンロード* フォルダーに `.iso` ファイルがある。

---

## パート 3 · 仮想マシンを作る

VMware Workstation で **File → New Virtual Machine…** をクリックし、ウィザードに次のように答えます。

| ウィザード画面 | 選択 |
|---|---|
| Type of configuration | **Typical** |
| Install from | **Installer disc image file (iso)** → *Browse…* → Debian の `.iso` |
| Guest operating system | **Linux**、バージョン **Debian 12.x 64-bit**（または一覧で最新の *Debian*。ただのラベルです） |
| Virtual machine name | `OUTAGE-Bench` |
| Disk size | **80 GB**、*Store virtual disk as a single file* |

最後の画面で *Finish* の前に **Customize Hardware…** をクリックします。

| ハードウェア | 設定 |
|---|---|
| Memory | **8192 MB**（8 GB）。パート 9（ローカル AI）をするなら **12–16 GB** |
| Processors | 合計 **4** コア（例：プロセッサ 1 × コア 4） |
| Processors → *Virtualize Intel VT-x/EPT or AMD-V/RVI* | ✔ オン（今は不要、将来のため） |
| Network Adapter | **NAT** |
| Sound card, Printer | 削除してかまいません |

**Close → Finish** をクリックします。*Easy Install* が表示されても Debian では使われません。問題ありません。

**このように表示されれば OK：** 例の VM：メモリ 8 GB、プロセッサ 4、NAT。このテスト VM のディスクは 20 GB です。80 GB あれば全社分の余裕があります。

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

✅ **確認：** 左のライブラリに `OUTAGE-Bench` VM が、メモリ 8 GB、プロセッサ 4、ディスク 80 GB、NAT で表示される。

---

## パート 4 · Debian 13 のインストール

**Power on this virtual machine** をクリックします。VM ウィンドウ内をクリックすると入力でき、**Ctrl + Alt** でマウスが戻ります。

インストーラーは次のように進めます（矢印キーで移動、**Space** でチェック、**Enter** で次へ）。

| インストーラー画面 | 答え |
|---|---|
| ブートメニュー | **Graphical install** |
| 言語 / 地域 / キーボード | お好みで |
| Hostname | `outage`（どんな名前でも可） |
| Domain name | **空のまま** |
| Root password | **空のまま** → あなたのユーザーに自動で `sudo` が付きます |
| Full name / Username | 例：`player` — 覚えておいてください |
| Password | 決めて覚えておいてください |
| Partitioning | **Guided – use entire disk** → 唯一のディスク → **All files in one partition** → **Finish partitioning** → **Yes** |
| パッケージマネージャー | 自国のミラー → `deb.debian.org` で可 → プロキシは **空のまま** |
| Popularity contest | **No** |
| Software selection | ☐ *Debian desktop environment*（外す、不要） · ☑ **SSH server** · ☑ **standard system utilities** |
| GRUB のインストール | **Yes** → `/dev/sda` |
| Installation complete | **Continue** — VM が再起動します |

再起動後、文字のログイン画面が出ます。ユーザー名とパスワードを入力します（パスワードは入力中に表示されません。正常です）。

VM の IP アドレスを確認してメモします。

```bash
ip -br a
```

`lo` ではない行を見ます。例：`ens33  UP  192.168.126.135/24`。`/24` の前が IP です（ここでは `192.168.126.135`）。

**このように表示されれば OK：**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

✅ **確認：** `sudo whoami` が `root` を表示し、VM の IP をメモした。

---

## パート 5 · PC から SSH で接続

VMware のウィンドウでも入力できますが、PC のターミナルからのほうがコピー＆ペーストがずっと楽です。

1. Windows で **ターミナル**（または PowerShell）を開きます。
2. 接続します（パート 4 のユーザー名と IP を使います）。

```bash
ssh player@192.168.126.135
```

3. 初回は `Are you sure you want to continue connecting?` と聞かれます → `yes` と入力し、パスワードを入力します。

これ以降、**このガイドのコマンドはすべてこの SSH ウィンドウ（VM の中）で実行**します。

> 💡 **ここでスナップショットを取りましょう。** VMware で **VM → Snapshot → Take Snapshot…**、名前は `clean Debian`。あとで大きな問題が起きても、数秒でこの時点に戻れます。

✅ **確認：** プロンプトが `player@outage:~$` のように表示される。

---

## パート 6 · OUTAGE-Bench のインストール

**6-1 · プロジェクトをダウンロード**

```bash
sudo apt-get install -y git
```

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
```

```bash
cd OUTAGE-Bench
```

**6-2 · Docker と containerlab をインストール**（スクリプト 1 つで全部やります。数分かかります）

```bash
bash lab/01-host-setup/setup-host.sh
```

基本ツール、Docker Engine（署名付きの Docker 公式リポジトリから）、containerlab をインストールし、あなたを `docker` グループに追加し、最後にバージョンの一覧を表示します。

**6-3 · ログアウトして再ログイン** — 新しい `docker` グループを有効にするために必要です。

```bash
exit
```

```bash
ssh player@192.168.126.135
```

```bash
cd OUTAGE-Bench
```

**6-4 · 2 台の仮想ルーターでラボを試す**

```bash
docker run --rm hello-world
```

```bash
bash lab/02-smoke-test/deploy.sh
```

```bash
bash lab/02-smoke-test/verify.sh
```

```bash
bash lab/02-smoke-test/destroy.sh
```

**6-5 · 最初の仮想会社 Garage Labs を作る**（初回はイメージを 4 つダウンロードするので数分かかります）

```bash
./outage lab up garage-labs
```

```
[pc1] ── [gw] ── [sw] ──┬── [web]  nginx
 オフィス ルーター スイッチ ├── [dns]  BIND9
                         └── [db]   PostgreSQL
```

**このように表示されれば OK：**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

✅ **確認：** `hello-world` が *Hello from Docker!* を表示し、`verify.sh` が **PASS 6 / FAIL 0**、`lab up` が **Health: 4/4** で終わる。

> 💡 スナップショットをもう 1 つ：`OUTAGE-Bench installed`。

---

## パート 7 · 最初の障害を解く

**7-1 · ゲーム開始。** 会社をリセットし、何かを壊し、チケットを表示します。**ここから時計が動きます。**

```bash
./outage play garage-labs --level easy
```

チケットをよく読んでください。ユーザーが見ている症状だけが書かれ、原因は決して書かれていません。

**7-2 · 何が赤いかチェッカーに聞く。**

```bash
./outage check
```

ヘルスチェックの一覧と、失敗している項目を表示します。すべて緑になれば勝ちです。

**7-3 · 調査する。** ノードでシェルを開きます。ノードは `pc1`、`gw`、`sw`、`web`、`dns`、`db` です。

```bash
./outage shell pc1
```

そのノードの *中* に入りました。`ip a`、`ip route`、`ping`、`dig`、`curl` など普通の Linux ツールで問題を追いかけます。`exit` で VM に戻り、次に怪しいノードを開きます。

> オンコールのエンジニアのように進めましょう。ユーザーが見ている場所（`pc1`）から始めて、経路を 1 段ずつたどります（ルーター → スイッチ → サーバー）。`shell` や `run` で実行したコマンドはすべてポストモーテムに記録されます。

**7-4 · 直す。** 原因を見つけたノードで直し、もう一度確認します。

```bash
./outage check
```

**RECOVERED!** と出れば時計が止まり、得点とランクが表示されます。

**行き詰まったら？**

| コマンド | 内容 | コスト |
|---|---|---|
| `./outage hint` | 次のヒントを見る | 1 つにつき −150 点 |
| `./outage giveup` | ゲームを終えて原因を見る | ランク F |
| `./outage status` | 現在のゲームと時間を見る | 無料 |

**7-5 · ポストモーテムを読む** — 原因、対処、タイムライン、再発防止：

```bash
./outage report
```

**点数の仕組み：** 1000 点から始まります。easy は 5 分が無料（normal 10 分、hard 15 分）、それ以降は 2 秒ごとに 1 点減ります。ヒントは 150 点、危険なコマンド（やみくもな削除など）は 100 点減点。ランク：S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D それ未満。

次は `--level normal` や `--level hard` も試してください。`./outage list` で全シナリオを表示、`--seed 42` で同じゲームを再現できます。

**このように表示されれば OK：**

![a ticket arrives](../../assets/screenshots/m1-02-02-e1-ticket.png)

<details>
<summary><b>ネタバレ:</b> 1 ゲームを画面で追う (Garage Labs h1)</summary>

チケットが届きます。

![チケットが届きます。](../../assets/screenshots/m1-02-08-h1-ticket.png)

`./outage check`：5 つ中 3 つが合格。

![/outage check`：5 つ中 3 つが合格。](../../assets/screenshots/m1-02-09-h1-check-3of5.png)

1 つ目の障害を直すと 4/5。

![1 つ目の障害を直すと 4/5。](../../assets/screenshots/m1-02-10-h1-mtu-fixed.png)

2 つ目を直してもまだ 4/5 — 3 つ目があります。

![2 つ目を直してもまだ 4/5 — 3 つ目があります。](../../assets/screenshots/m1-02-11-h1-dns-fixed.png)

すべて直すと RECOVERED、時間と点数が出ます。

![すべて直すと RECOVERED、時間と点数が出ます。](../../assets/screenshots/m1-02-12-h1-recovered.png)

ポストモーテムと `lab down`。

![ポストモーテムと `lab down`。](../../assets/screenshots/m1-02-13-h1-report-lab-down.png)

</details>

✅ **確認：** **RECOVERED!** を見た（または降参した）、そして `./outage report` がポストモーテムを表示する。

---

## パート 8 · Web 画面

ここまでのことは、PC のブラウザでもできます。

```bash
./outage web --host 0.0.0.0
```

次のようなアドレスが表示されます。

```
OUTAGE-Bench web is running. Open:

  http://192.168.126.135:8765/?token=K7Q2M9XW4P
```

1. `?token=…` を含む **アドレス全体** を PC のブラウザ（Chrome、Edge など）に貼り付けます。
2. トークンはこの画面のパスワードです。正確に入力してください。`web` を起動するたびに変わります。
3. 使っている間は SSH ウィンドウを開いたままにします。そこで **Ctrl + C** を押すと Web 画面が止まります。

Web 画面では、モデルの一覧、AI の実行開始、結果の一覧、リーダーボード用の提出テキスト作成ができます。

**このように表示されれば OK：**

![the web screen in a browser](../../assets/screenshots/m4-01-01-web-screen.png)

✅ **確認：** PC のブラウザで OUTAGE-Bench のページが開く。

---

## パート 9 · 無料のローカル AI に解かせる

有料の API キーは不要です。**Ollama** が VM の中で小さなモデルを無料で動かします。クラウドのモデルより遅いですが、費用はかかりません。

> 先に VM のメモリを増やします。VM を止め（`sudo poweroff`）、*VM Settings* で **Memory を 12–16 GB** にして、再び起動します。

**9-1 · Ollama のインストールと小さなモデルのダウンロード**（約 2.5 GB）

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

```bash
ollama pull qwen3:4b
```

**9-2 · OUTAGE-Bench が認識しているか確認。** ローカルモデルは自動で見つかります。キーもウィザードも不要です。

```bash
./outage model list
```

`qwen3:4b (Ollama)` が ready と表示されるはずです。

**9-3 · シナリオを 1 つ解かせる**

```bash
./outage bench --model qwen3:4b --scenario e1 --seeds 1
```

何回実行するかを表示し、`Start? [y/N]` と聞きます → `y` と入力します。

一覧から選ぶなら `./outage bench --pick`、または Web 画面で **Run** を押します。

AI も同じチケットを受け取り、使えるツールは 4 つだけです：チケットを読む、アラートを読む、ノードでコマンドを 1 つ実行する、レポートを提出する。人と同じルール、同じ点数で解きます。1 回の実行はツール呼び出し 60 回か 30 分で止まります。

> 有料・無料のクラウドモデル（Anthropic、OpenAI、Gemini、GitHub Models、Groq、OpenRouter など）は `./outage model add` で追加します。キーはあなたのマシンにだけ残ります。[07 ベンチ](../../07-Bench/README/README.ja.md) を参照。

**このように表示されれば OK：**

![model list with an Ollama model ready](../../assets/screenshots/m3-01-01-model-list-ollama-ready.png)

✅ **確認：** 実行が結果の 1 行（復旧したか、時間、点数）で終わる。

---

## パート 10 · 結果をリーダーボードに送る

終わったゲームはすべて（あなたのものもモデルのものも）VM に保存されます。**あなたが選ぶまで何も送信されません。**

1. 提出用テキストを作ります。

```bash
./outage submit
```

（`./outage submit --list` で送る内容を先に確認できます。Web 画面には **Make a submission** ボタンがあります。）

2. 表示されたテキストを全部コピーします。
3. GitHub でリポジトリ → **Issues → New issue → 📊 Result submission** を開き、フォームに貼り付けて送信します。
4. ボットがすべてを再チェックし（点数、記録されたコマンド、キーや個人情報がないこと）、プルリクエストを作ります。メンテナーがマージすると、すべてのコマンドのリプレイ付きで **[リーダーボード](https://jongwooish.github.io/OUTAGE-Bench/)** に表示されます。

**このように表示されれば OK：**

![the bot comment and the pull request](../../assets/screenshots/m4-01-02-bot-comment-and-pr.png)

✅ **確認：** ボットがあなたの Issue に「チェックに合格した」とコメントする。

---

## パート 11 · 止める・保存する・再開する

**今日はここまで：**

```bash
./outage lab down
```

```bash
sudo poweroff
```

**あとで再開：** VMware で VM を起動し、SSH で接続して（パート 5）、次を実行します。

```bash
cd OUTAGE-Bench
```

```bash
git pull
```

```bash
./outage lab up garage-labs
```

`git pull` で最新のシナリオと修正を取得します。

---

## うまくいかないとき

| 表示 | 対処 |
|---|---|
| `permission denied ... docker.sock` | セットアップ後にログアウト・ログインしていません（6-3）。今やってください。 |
| `ssh: connect ... timed out` | VM が止まっているか IP が変わりました。VMware の画面で `ip -br a` を実行します。 |
| 貼り付けた後に行が消える | **1 行ずつ** 貼り付けてください。 |
| PC で Web ページが開かない | `--host 0.0.0.0` で起動しましたか？ IP は VM のものですか？ `?token=…` まで入っていますか？ |
| `Health` が 4/4 にならない | `./outage lab reset` を実行します。 |
| ディスクがいっぱい | `df -h` で確認し、`docker system prune` で古いイメージを削除します。 |
| その他 | スナップショットに戻るか、[08 トラブルシューティング](../../08-Troubleshooting/README/README.ja.md) を参照。 |

詳しく：[02 使い方](../../02-How-to-Use/README/README.ja.md)（全コマンド）· [07 ベンチ](../../07-Bench/README/README.ja.md)（AI モデル）
