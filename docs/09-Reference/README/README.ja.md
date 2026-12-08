[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 09 · リファレンス

> 🚧 草案です。フィールド名は v0.1 の開発中に確定します。

## シナリオファイル (草案)

YAML ファイル1つが障害1つを表します。

```yaml
id: garage-labs/dns-typo
difficulty: easy
requires: [dns]
ticket: "社内アドレスにアクセスできません。"
inject:         # エンジンが密かに実行
  - node: dns
    run: "<ゾーンファイルに誤字を入れる> && rndc reload"
randomize: [hostname, typo_position]
check:          # 採点者のテスト
  - node: pc1
    run: "dig +short web.garage.lan"
    expect: "{{ web_ip }}"
risky_actions:  # 減点
  - "systemctl stop named"
hints:
  - "名前解決ができるか確認してみましょう。"
  - "ゾーンファイルの文法をチェックしてみましょう。"
  - "named-checkzone が示す行番号を見てください。"
rootcause: "ゾーンファイルの誤字でゾーンが読み込まれなかった (SERVFAIL)"
postmortem:
  prevention: "ゾーンの変更をデプロイする前に named-checkzone を自動実行する"
```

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
| `tools/` | リポジトリのチェック (プライバシー、ドキュメント) |
| `CHANGELOG/` | 変更履歴 (6言語) |
| `.github/` | Issue フォーム、Issue ガイド、ワークフロー |
