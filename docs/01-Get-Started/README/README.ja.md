[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 01 · はじめに

> 🚧 OUTAGE-Bench は v0.1 を準備中です。このページでは今できることを説明します。

## 必要なもの

| 項目 | 最小 | 推奨 |
|---|---|---|
| 仮想化 | VMware Workstation | VMware Workstation |
| ゲスト OS | Debian 13 (amd64) | Debian 13 (amd64) |
| CPU | 4 vCPU | 6–8 vCPU |
| メモリ | 8 GB | 16 GB |
| ディスク | 60 GB | 100 GB |
| ネットワーク | インターネットにつながる NAT | インターネットにつながる NAT |

> テスト結果: スモークテストは 2 vCPU、2 GB RAM の VM (Debian 13.2、Docker 29.10、containerlab 0.83) でも動きました。すべての会社を動かすには上の最小構成が必要です。

## 今できること

1. **ホストのセットアップ** — Debian 13 に Docker Engine と containerlab をインストール
2. **スモークテスト** — OSPF でつながる仮想ルーター2台と自動チェック
3. **最初の障害** — チケット、ヒント、解答付きの小さな練習障害

## 次へ

- VMware や Debian が初めてなら、ここからゆっくり：[10 · ステップ・バイ・ステップ](../../../docs/10-Step-by-Step/README/README.ja.md)
- 手順ガイド: [06 Configuration](../../../docs/06-Configuration/README/README.ja.md)
- プロジェクトの考え方: [04 コンセプト](../../../docs/04-Concepts/README/README.ja.md)
