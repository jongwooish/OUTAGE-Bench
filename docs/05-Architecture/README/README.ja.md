[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 05 · アーキテクチャ

> 🚧 v0.1 向けの設計案です。*now* と書かれた部分はすでにあります。

```
outage (CLI / Web 画面)
 ├─ lobby      セッションごとに専用のラボを作成
 ├─ lab        containerlab トポロジーのデプロイ・リセット・削除      (now: lab/)
 ├─ engine     シナリオ → シード → 注入 → タイマー → 判定 (Python 標準ライブラリのみ)
 ├─ checker    docker exec で状態を集めて比較                           (now: verify.sh)
 ├─ recorder   すべてのコマンドを記録し、ユーザー名・パス・実際の IP を除去
 ├─ reporter   ポストモーテムを作成
 └─ web        モデル選択、キー、実行、比較、提出、リプレイビューア
bench/
 ├─ mcp-server AI が使えるツールは4つだけ:
 │             run_command, read_ticket, read_alerts, submit_report
 ├─ providers  OpenAI 互換 / Anthropic / Gemini、モデル一覧、ローカル AI 検出
 ├─ runner     モデル (最大10) × シナリオ20 × シード
 ├─ roster     おすすめ Top 10
 ├─ watch      新しいモデル・バージョンを検出
 └─ results    結果 JSON (削除しない)
```

## 設計のルール

- **答えはサーバーだけにある。** 障害の内容、原因、シードは人にも AI にも見せません。
- **セッションごとに専用のラボ。** あるセッションが別のセッションに影響しません。
- **いつでもリセットできる。** どんなミスもラボをリセットすれば元に戻せます。
- **エンジンは Python 標準ライブラリのみ。** AI の部分 (`bench/`) は追加のライブラリを使います。

## エディション (予定)

| エディション | 内容 |
|---|---|
| ラボ | Linux VM + インストールスクリプト (プレイとベンチマーク) |
| OVA | VMware に取り込むだけの完成済み VM |
| Web | ブラウザで見るリーダーボードとリプレイビューア (観戦用) |
