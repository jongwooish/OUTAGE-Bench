[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 06 · Configuration

空の PC から最初の練習障害まで、手順どおりに進めます。

## ステップ1 · VM を作る

VMware Workstation → **Create a New Virtual Machine**

| 項目 | 値 |
|---|---|
| インストーラー | Debian 13 netinst ISO (amd64) |
| CPU | 4個以上 |
| メモリ | 8 GB 以上 (16 GB 推奨) |
| ディスク | 60 GB 以上 |
| ネットワーク | NAT |

作成後、**VM Settings → Processors** で **Virtualize Intel VT-x/EPT or AMD-V/RVI** を有効にします。今は使いませんが、後で Windows Server ノードが使います。

**このように表示されれば OK：**

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

## ステップ2 · Debian 13 をインストール

- **root のパスワードは空のままにします。** すると最初に作るユーザーが自動的に `sudo` を使えます。
  (root のパスワードを設定しても問題ありません。ラボのスクリプトは `root` でも動きます。)
- 小さな **netinst** イメージを推奨します。DVD/BD イメージからインストールすると `cdrom:` のソースが残りますが、`setup-host.sh` が自動で無効にします。
- *Software selection* で **SSH server** と **standard system utilities** を選びます。デスクトップは任意です。

インストール後、ログインして確認します。

```bash
grep -E 'PRETTY_NAME|VERSION_CODENAME' /etc/os-release   # Debian 13 / trixie
sudo whoami                                             # root
ip -br a                                                # VM の IP アドレス
```

**このように表示されれば OK：**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

## ステップ3 · OUTAGE-Bench を取得

```bash
sudo apt-get install -y git
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
```

> ヒント: 自分の PC から SSH で作業することもできます: `ssh <ユーザー>@<VM-IP>`

**このように表示されれば OK：**

![git clone](../../assets/screenshots/m1-00-03-git-clone.png)

## ステップ4 · Docker と containerlab をインストール

```bash
bash lab/01-host-setup/setup-host.sh
```

| 順番 | スクリプトの処理 |
|---|---|
| 1 | 基本ツールをインストール (curl、jq、git、tcpdump、dig …) |
| 2 | Docker 公式リポジトリから **Docker Engine** をインストール (署名を検証) |
| 3 | ユーザーを `docker` グループに追加 |
| 4 | containerlab 公式 apt リポジトリから **containerlab** をインストール |
| 5 | FRR ルーターのイメージを取得 |
| 6 | バージョンの概要を表示 |

> containerlab のリポジトリは、公式のインストール手順どおり `[trusted=yes]` で追加されます。これはリポジトリの署名を検証しないという意味です。Docker のリポジトリは署名鍵で検証されます。

**一度ログアウトして再ログインしてから** 確認します。

```bash
docker run --rm hello-world   # sudo なしで動けば OK
containerlab version
```

**このように表示されれば OK：**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

## ステップ5 · スモークテスト (ルーター2台、OSPF)

```
   [ r1 ]  lo 1.1.1.1                    [ r2 ]  lo 2.2.2.2
      eth1 10.0.12.1/30 ─────────────── eth1 10.0.12.2/30
                      OSPF area 0
```

```bash
bash lab/02-smoke-test/deploy.sh
bash lab/02-smoke-test/verify.sh
```

| # | チェック |
|---|---|
| 1 | 2つのコンテナが動いているか |
| 2 | OSPF ネイバーの状態が **Full** か |
| 3 | お互いのループバックを OSPF で学習したか |
| 4 | ping 1.1.1.1 → 2.2.2.2 が成功するか |

期待値: **PASS 6 / FAIL 0**。このチェックは OUTAGE-Bench の採点者の小型版です。

ルーターの中をのぞく:

```bash
sudo docker exec -it clab-outage-smoke-r1 vtysh
show ip ospf neighbor
show ip route
```

**このように表示されれば OK：**

![smoke test deploy](../../assets/screenshots/m1-00-05-deploy.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

## ステップ6 · 最初の障害

```bash
bash lab/03-first-outage/break.sh   # チケットが届く
# 原因を探して直す
bash lab/03-first-outage/check.sh   # 復旧した？ どれくらいかかった？
```

ヒント: `lab/03-first-outage/hints.md` · 解答 (復旧後に): `lab/03-first-outage/answer.md`

きれいな状態からやり直す: `bash lab/02-smoke-test/deploy.sh` (`--reconfigure` で再デプロイします)

## ステップ7 · 片付け

```bash
bash lab/02-smoke-test/destroy.sh
```

**このように表示されれば OK：**

![smoke test destroyed](../../assets/screenshots/m1-00-07-destroy.png)

## ステップ8 · 最初の会社: Garage Labs

```
[pc1] 10.0.1.10 ── [gw] ── [sw] ──┬── [web] 10.0.2.10  nginx
 オフィス LAN      ルーター スイッチ ├── [dns] 10.0.2.53  BIND9 (garage.lan)
                                  └── [db]  10.0.2.20  PostgreSQL
```

```bash
./outage lab up garage-labs           # 初回はイメージ4つを取得するので数分かかります
```

期待値: `Health: 4/4`

シナリオを1つプレイします。コマンドは **1行ずつ**、前のコマンドが終わってから実行してください。

```bash
./outage play garage-labs --level easy
./outage check                         # どのチェックが赤いか表示
./outage shell pc1                     # 調べて直す
./outage hint                          # 詰まったときだけ (−150点)
./outage check                         # RECOVERED! → スコアとランク
./outage report                        # ポストモーテム: 原因、対処、再発防止
./outage lab down
```

うまくいかない？ → [08 トラブルシューティング](../../../docs/08-Troubleshooting/README/README.ja.md)

**このように表示されれば OK：**

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

## ステップ9 · すべての会社と最新化

会社ごとに一度起動して、正常に立ち上がることを確認します。同時に動かすのは 1 社だけで十分です。`./outage lab down <会社>` でメモリを空けます。

```bash
./outage lab up nightshift-corp
```

![Nightshift Corp. Health 6/6](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

```bash
./outage lab down nightshift-corp
```

```bash
./outage lab up maple-high
```

![Maple High Health 7/7](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

あとで `git pull` すると新しい会社と修正が届きます：

```bash
git pull
```

![git pull](../../assets/screenshots/m1-01-02-pull-31-files.png)

![git pull, new scenarios](../../assets/screenshots/m1-02-01-pull-harder-scenarios.png)

ときどき空きディスクを確認してください。イメージとラボが場所を使います：

```bash
df -h /
```

![df -h](../../assets/screenshots/m1-00-08-disk.png)
