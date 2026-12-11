[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 変更履歴

主な変更をここに記録します。バージョンは GitHub Release として公開されます。

## [未リリース]

### 追加
- リポジトリの骨組み: README、6言語のドキュメント、Issue フォーム、Issue ガイド
- `lab/01-host-setup`: Debian 13 ホストのセットアップ (Docker Engine、containerlab、FRR イメージ)
- `lab/02-smoke-test`: OSPF でつながる FRR ルーター2台と自動チェック (`verify.sh`)
- `lab/03-first-outage`: チケット、ヒント、解答付きの最初の練習障害
- CI: プライバシーチェック (秘密情報、トークン、マシン固有のパス)、shellcheck、YAML、ドキュメントのルール
- `outage` コマンドとエンジン: 仮想の会社の構築、障害投入、チェック、ヒント、スコア、ポストモーテム。
- Garage Labs (ルーター、スイッチ、Web、DNS、DB、オフィス PC) と難しいシナリオ5つ (easy 2, normal 2, hard 1)。
- シードで変わる IP 帯とドメイン、難易度別の減点なし時間、隠しシナリオチェック。
- コマンド記録(`outage shell`, `outage run`)と危険なコマンド −100点。
- `tools/check_scenarios.py` と `examples/custom-scenario`。
- AI ベンチ: 4つのツール、エージェントループ、OpenAI 互換 / Anthropic / Gemini 接続、モデルウィザード、ローカル AI 検出、`bench --pick`(最大10個)、結果 JSON、MCP サーバー。
- リーダーボード: 共通の結果形式、`outage submit`、提出ボット (Issue → 検査済みのプルリクエスト)、6言語の GitHub Pages リーダーボードとリプレイ、`outage web`。
- ドキュメント: `10 · ステップ・バイ・ステップ` — VMware で空の PC からリーダーボードまでゆっくり; README を再構成 (目次、主要コンポーネント、プロジェクト構成、コントリビュート、引用)
- Nightshift Corp.: VLAN を使う本社と専用線でつながる支社 (OSPF、ISP アップリンク)、ノード 8 台、シナリオ 5 つ。参加者とエージェント向けのノード説明 (`nodes.toml`)
