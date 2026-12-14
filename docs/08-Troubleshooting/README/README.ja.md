[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 08 · トラブルシューティング

OUTAGE-Bench を作る中で見つかった問題をここにまとめます。プロジェクトの進行に合わせてスクリーンショットも追加します。

| 症状 | 確認すること |
|---|---|
| `Could not read the Docker repository` | Docker 公式リポジトリがお使いのアーキテクチャの Debian 13 (trixie) に対応しているか。`sudo apt-get update` を実行してエラー全文を読んでください。 |
| `setup-host.sh` を実行した直後、赤い `[x]` 行の文字が `♦` に化ける | 古いパッケージが `root` での実行を拒否し、テキストコンソールは英語以外の文字を表示できません。現在のスクリプトを使ってください (`root` でも sudo ユーザーでも動き、英語で出力します)。 |
| `E: The repository 'cdrom://[Debian GNU/Linux ...]' does not have a Release file.` | Debian を DVD/BD イメージからインストールしたため、`/etc/apt/sources.list` に `cdrom:` のソースが残っています。現在の `setup-host.sh` はこれを自動で無効にし、公式ミラーを追加します。手動で直す場合は `deb cdrom:` の行を `#` でコメントアウトし、オンラインのソースがなければ `deb http://deb.debian.org/debian trixie main contrib non-free non-free-firmware` のような1行形式で追加してから `apt-get update` を実行してください。 |
| `E: Malformed entry 1 in sources file /etc/apt/sources.list.d/debian.sources (URI)` | `.sources` ファイルの入力や貼り付けで誤字や行頭の空白が入りました。ファイルを削除し、`/etc/apt/sources.list` に1行形式 (`deb http://...`) で追加してください。コマンドは VMware のコンソールではなく SSH で貼り付けるのがおすすめです。 |
| containerlab のインストール中に `usermod: user '' does not exist` (`root` で実行時) | 無視して問題ありません。containerlab のパッケージが実行ユーザーを `clab_admins` グループに追加しようとしますが、`root` なので対象のユーザーがいないだけです。`root` はそのまま containerlab を使えます。 |
| `./outage: No such file or directory` | リポジトリのフォルダで実行してください(`cd ~/OUTAGE-Bench`)。`git pull` で最新版を取得したかも確認してください。 |
| 0秒で `RECOVERED` になる、または直すコマンドが check より先に動いたように見える | 複数行をまとめて貼り付けています。コマンドは1行ずつ、前のコマンドが終わってから実行してください。 |
| nginx の起動時に `bind() to 0.0.0.0:80 failed (98: Address in use)` | nginx はすでに動いています。もう一度起動する前に `ps` で確認してください。 |
| `The lab was rebuilt during the game … does not count` | ゲーム中に `lab up` か `lab reset` を実行したため、障害がリセットされました。シナリオをやり直してください。 |
| `./outage lab up` が `Health: 3/4` 以下で終わる | 1分待ってから `./outage check` を実行してください。赤いままなら `./outage lab reset`。 |
| `permission denied ... docker.sock` | `setup-host.sh` の後に再ログインしていません。ログアウトして再ログインするか、再起動してください。 |
| FRR イメージを取得できない | VM にインターネット (NAT) が必要です。`ping -c 3 1.1.1.1` を試し、`docker pull quay.io/frrouting/frr:10.4.1` でエラーを確認してください。 |
| `containerlab: command not found` | `lab/01-host-setup/setup-host.sh` をもう一度実行し、概要を確認してください。 |
| OSPF が Full にならない | 1分ほど待ってから `sudo docker logs clab-outage-smoke-r1` を確認してください。 |
| デプロイ直後に `verify.sh` が FAIL | OSPF には 10–40 秒かかります。もう一度 `verify.sh` を実行してください。 |

## 実際に起きた問題の画面

### `./outage: No such file or directory`

新しいバージョンがまだ GitHub になく、`git pull` は *Already up to date* でした。公開後にもう一度 pull します。

![./outage: No such file or directory](../../assets/screenshots/m1-01-01-pull-not-pushed.png)

### 0 秒で `RECOVERED`

複数行をまとめて貼り付けたため、最初の確認より先に修正が実行されました。1 行ずつ実行してください。

![0 秒で `RECOVERED](../../assets/screenshots/m1-02-07-recovered-0s-error.png)

### `bind() ... failed (98: Address in use)`

nginx がすでに動いているのに、もう一度起動しました。

![bind() ... failed (98: Address in use)](../../assets/screenshots/m1-02-03-nginx-address-in-use.png)

## シナリオ作成中に出会った問題

> ⚠️ 以下には Garage Labs のシナリオの答えが出てきます。遊んだ後か、自分のシナリオで同じ問題に出会ったときに開いてください。

<details>
<summary><b>ネタバレ:</b> 正しい修正が効かない：containerlab の既定 MTU は 9500 (Garage Labs h1)</summary>

答え（`ip link set eth2 mtu 1500`）を入れても 4/5 で止まりました。containerlab は指定しないとリンクの MTU を **9500** で作るため、9500 のポートの間に 1500 のポートが 1 つあり、大きなフレームが捨てられ続けました。

![stuck at 4/5](../../assets/screenshots/m1-02-05-h1-not-recovered-error.png)

![eth1/3/4 MTU 9500](../../assets/screenshots/m1-02-06-h1-mtu-9500-cause.png)

今はすべてのトポロジーのすべてのリンクに `mtu: 1500` を書いています。自分で会社を作るときも同じようにしてください。

</details>

<details>
<summary><b>ネタバレ:</b> 早すぎる復旧：管理ネットワーク経由でラボを迂回していた (Garage Labs n2)</summary>

本当に直す前に RECOVERED と出ました。コンテナには containerlab が作った管理用インターフェース（eth0）があり、通信が壊れた経路を避けてそちらを通っていました。

![3/4 before the fix](../../assets/screenshots/m2-01-04-n2-check-3of4-error.png)

![recovered too early](../../assets/screenshots/m2-01-05-n2-recovered-too-early-error.png)

![traffic left through eth0](../../assets/screenshots/m2-01-06-n2-curl-via-mgmt-cause.png)

![isolated lab, 4/4](../../assets/screenshots/m2-01-08-lab-up-isolated-4of4.png)

その後の本当の修正の流れ：

![n2-check-2of4](../../assets/screenshots/m2-01-09-n2-check-2of4.png)

![n2-arp-permanent](../../assets/screenshots/m2-01-07-n2-arp-permanent.png)

![n2-arp-fixed-3of4](../../assets/screenshots/m2-01-10-n2-arp-fixed-3of4.png)

![n2-recovered](../../assets/screenshots/m2-01-11-n2-recovered.png)

今はラボ構築後にすべてのノードの eth0 を落とすので、ノード間は会社のネットワークだけで通信します。最後の画像は隔離後も正常なラボです。

</details>

<details>
<summary><b>ネタバレ:</b> ファイルを直したのにチェックが赤いまま (Garage Labs e2)</summary>

設定ファイルは直したのに何も変わりませんでした。サービスは起動時か再読み込み時にしかファイルを読まないので、それまでは効果がありません。

![3/5 at the start](../../assets/screenshots/m2-01-01-e2-check-3of5.png)

![file edited, still 3/5](../../assets/screenshots/m2-01-02-e2-file-only-still-3of5.png)

![recovered after the reload](../../assets/screenshots/m2-01-03-e2-recovered.png)

Garage Labs n1 でも同じ教訓、そして記録係が書くポストモーテム：

![n1: rndc reload, recovered](../../assets/screenshots/m1-02-04-n1-verified.png)

![postmortem](../../assets/screenshots/m2-02-01-e2-seed7-report-recorder.png)

設定を直したらサービスを再読み込み・再起動し（`rndc reload`、`nginx -s reload`、`maple-dhcpd restart` など）、もう一度 `./outage check` を実行します。

</details>

<details>
<summary><b>ネタバレ:</b> 上の 2 つの問題の全画面</summary>

0 秒復旧と nginx エラーの全画面です。実行したコマンドも見えます。

![0-second recovery, full screen](../../assets/screenshots/m1-02-07-h1-zero-seconds-error.png)

![nginx Address in use, full screen](../../assets/screenshots/m1-02-03-e1-not-broken-error.png)

</details>

それでも解決しない場合は 🐞 Bug report を投稿してください: [Issue ガイド](../../../.github/issue-guide/README/README.ja.md)
