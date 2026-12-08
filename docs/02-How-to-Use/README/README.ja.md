[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 02 · 使い方

> 🚧 *予定* と書かれたコマンドは v0.1 の開発中に追加されます。

## 今使えるもの

| コマンド | 内容 |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | Docker と containerlab をインストール |
| `bash lab/02-smoke-test/deploy.sh` | 仮想ルーター2台を起動 |
| `bash lab/02-smoke-test/verify.sh` | ラボをチェック (期待値 PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | ラボを削除 |
| `bash lab/03-first-outage/break.sh` | 練習障害を開始 |
| `bash lab/03-first-outage/check.sh` | 復旧を確認し、かかった時間を表示 |

## 予定 (v0.1)

| コマンド | 内容 |
|---|---|
| `outage lab up <会社>` | 仮想の会社を起動 |
| `outage play <会社> --level easy` | シナリオをプレイ |
| `outage play --random` | ランダム出動: どの会社のどの障害か分からないまま開始 |
| `outage hint` | 次のヒントを表示 (減点) |
| `outage check` | 採点者に復旧したか確認 |
| `outage report` | ポストモーテムを表示 |
| `outage model add` | ウィザードで AI モデルを追加 (コーディング不要) |
| `outage bench --pick` | 最大10モデルを選んでベンチマークを実行 |
| `outage web` | ブラウザで Web 画面を開く |
