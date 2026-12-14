[English](../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 03 · シナリオガイド

> 🚧 v0.1 向けのシナリオを作成中です。ここにはチケットだけを載せ、原因は公平な挑戦のために伏せています。

会社ごとにシナリオ5つ: 🟢 易2、🟡 普通2、🔴 難1

> シナリオはわざと難しく作っています。コマンド1行では直らず、症状と原因は別の場所にあり、障害が重なり、チケットには問題ではない内容が混ざることもあります。

## 🏠 Garage Labs
| | チケット |
|---|---|
| 🟢 e1 | "Our website is down and customers are calling. It worked an hour ago." (サイトが落ちて、お客さんから電話が鳴りっぱなし。1時間前は動いていた。) |
| 🟡 n1 | "Since this morning nobody in the office can open our website. …" (今朝からオフィスの誰もサイトを開けない。開発者は何も変えていないし、サーバールームからは問題ないと言う。) |
| 🔴 h1 | "After last night's maintenance everything is weird. …" (昨夜のメンテナンス以降すべてがおかしい。写真ギャラリーのページが最後まで表示されない …) |
| 🟢 e2 | "Since this morning's deploy every visitor gets a 'Forbidden' page instead of our website. …" (今朝のデプロイ以降、すべての訪問者にサイトの代わりに 'Forbidden' ページが出る。開発者は新しいトップページを上げただけだと言う。) |
| 🟡 n2 | "Yesterday the network team swapped some hardware in the server room. Now the website doesn't work from the office PC. …" (昨日ネットワークチームがサーバールームの機器を交換した。それ以降オフィスの PC からサイトが使えない。チームは DNS を2回確認したと言う。) |

## 🏢 Nightshift Corp.
| | チケット |
|---|---|
| 🟢 e1 | 「昨夜の席替えのあと、本社の受付 PC から何も開けません …」 |
| 🟢 e2 | 「イントラネットが開きません。本社も支社もだめです。…」 |
| 🟡 n1 | 「昨日の夜から、支社から本社のものに何もつながりません …」 |
| 🟡 n2 | 「今朝プロバイダーがモデムを交換してから、会社全体がインターネットにつながりません。…」 |
| 🔴 h1 | 「支社への専用線をアップグレードしてから、支社の接続がついたり切れたりします。…」 |

**構築して正常な状態：**

![Nightshift Corp.](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

<details>
<summary>各シナリオの開始時に `./outage check` が表示する画面（軽いヒント）</summary>

**e1**

![e1 check](../../assets/screenshots/m5-02-01-nightshift-e1-check.png)

**e2**

![e2 check](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

**n1**

![n1 check](../../assets/screenshots/m5-02-03-nightshift-n1-check.png)

**n2**

![n2 check](../../assets/screenshots/m5-02-04-nightshift-n2-check.png)

**h1**

![h1 check](../../assets/screenshots/m5-02-05-nightshift-h1-check.png)

</details>

## 🏫 Maple High
| | チケット |
|---|---|
| 🟢 e1 | 「今朝 3 階のコンピューター室で電源を入れたノート PC だけインターネットにつながりません …」 |
| 🟢 e2 | 「3 階全体がつながりません。ポータルもインターネットも、教員のサインインもだめです。…」 |
| 🟡 n1 | 「週末のサーバー移設以来、先生が成績管理にサインインできません。…」 |
| 🟡 n2 | 「今日は学校全体がとても遅いです。…」 |
| 🔴 h1 | 「3 階のオンライン授業の動画が止まってばかりです。…」 |

**構築して正常な状態：**

![Maple High](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

<details>
<summary>各シナリオの開始時に `./outage check` が表示する画面（軽いヒント）</summary>

**e1**

![e1 check](../../assets/screenshots/m5-03-02-maple-e1-check.png)

**e2**

![e2 check](../../assets/screenshots/m5-03-03-maple-e2-check.png)

**n1**

![n1 check](../../assets/screenshots/m5-03-04-maple-n1-check.png)

**n2**

![n2 check](../../assets/screenshots/m5-03-05-maple-n2-check.png)

**h1**

![h1 check](../../assets/screenshots/m5-03-06-maple-h1-check.png)

</details>

## 🖥 CloudNine Hosting
| | チケット |
|---|---|
| 🟢 e1 | 「昨夜ネットワークチームが古いアクセスルールを整理してから、お客様がすべてのページでデータベースエラーを見ています …」 |
| 🟢 e2 | 「今朝のロードバランサー更新以来、ショップのすべてのページに 502 のエラーページが出ます。…」 |
| 🟡 n1 | 「ショップを再読み込みすると 2 回に 1 回ほど失敗します …」 |
| 🟡 n2 | 「edge1 は 09:00 から計画メンテナンス中です … それ以来ショップ全体がお客様に見えません。…」 |
| 🔴 h1 | 「最初はデータベースエラー、次にショップサーバー 1 が応答しなくなり、今は何も動きません。…」 |

## 固定の部分とランダムの部分

| 部分 | 固定 / ランダム |
|---|---|
| 会社の構成 | 固定 |
| 障害の種類 | 固定 |
| IP 帯、ホスト名、障害の場所 | ランダム (シード) |
