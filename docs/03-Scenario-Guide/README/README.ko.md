[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 03 · 시나리오 가이드

> 🚧 v0.1용 시나리오를 만드는 중이에요. 여기에는 민원만 적어 두고, 원인은 공정한 도전을 위해 숨겨요.

회사마다 시나리오 5개: 🟢 쉬움 2, 🟡 보통 2, 🔴 어려움 1

> 시나리오는 일부러 어렵게 만들어요. 명령 한 줄로는 안 끝나고, 증상과 원인이 다른 곳에 있고, 장애가 겹쳐 있고, 티켓에 문제가 아닌 내용이 섞여 있을 수 있어요.

## 🏠 Garage Labs
| | 민원 |
|---|---|
| 🟢 e1 | "Our website is down and customers are calling. It worked an hour ago." (웹사이트가 다운됐어요. 고객 전화가 빗발쳐요. 한 시간 전엔 됐어요.) |
| 🟡 n1 | "Since this morning nobody in the office can open our website. …" (오늘 아침부터 사무실에서 아무도 웹사이트를 못 열어요. 개발자들은 바꾼 게 없고 서버실에선 잘 된대요.) |
| 🔴 h1 | "After last night's maintenance everything is weird. …" (어젯밤 점검 이후로 다 이상해요. 사진 갤러리 페이지가 끝까지 안 떠요 …) |
| 🟢 e2 | "Since this morning's deploy every visitor gets a 'Forbidden' page instead of our website. …" (오늘 아침 배포 이후 모든 방문자에게 웹사이트 대신 'Forbidden' 페이지가 떠요. 개발자는 새 홈페이지만 올렸대요.) |
| 🟡 n2 | "Yesterday the network team swapped some hardware in the server room. Now the website doesn't work from the office PC. …" (어제 네트워크 팀이 서버실 장비를 교체했어요. 그 뒤로 사무실 PC에서 웹사이트가 안 돼요. 팀은 DNS는 두 번이나 확인했대요.) |

## 🏢 Nightshift Corp.
| | 민원 |
|---|---|
| 🟢 e1 | "어젯밤 자리 배치를 바꾼 뒤로 본사 안내데스크 PC에서 아무것도 안 열려요 …" |
| 🟢 e2 | "인트라넷이 안 열려요. 본사도 지점도 다 안 돼요. …" |
| 🟡 n1 | "어제 저녁부터 지점에서 본사 쪽이 하나도 안 돼요 …" |
| 🟡 n2 | "오늘 아침 통신사가 모뎀을 바꾼 뒤로 회사 전체가 인터넷이 안 돼요. …" |
| 🔴 h1 | "지점 전용선을 업그레이드한 뒤로 지점 연결이 됐다 안 됐다 해요. …" |

**설치가 끝나고 정상인 모습:**

![Nightshift Corp.](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

<details>
<summary>시나리오마다 시작할 때 `./outage check`가 보여 주는 화면 (약한 힌트)</summary>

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
| | 민원 |
|---|---|
| 🟢 e1 | "오늘 아침 3층 컴퓨터실에서 켠 노트북만 인터넷이 안 돼요 …" |
| 🟢 e2 | "3층 전체가 먹통이에요. 포털도, 인터넷도, 교사 로그인도 안 돼요. …" |
| 🟡 n1 | "주말에 서버를 옮긴 뒤로 선생님들이 성적 관리에 로그인을 못 해요. …" |
| 🟡 n2 | "오늘 학교 전체가 엄청 느려요. …" |
| 🔴 h1 | "3층 온라인 수업 영상이 계속 멈춰요. …" |

**설치가 끝나고 정상인 모습:**

![Maple High](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

<details>
<summary>시나리오마다 시작할 때 `./outage check`가 보여 주는 화면 (약한 힌트)</summary>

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
| | 민원 |
|---|---|
| 🟢 e1 | "어젯밤 네트워크팀이 오래된 접근 규칙을 정리한 뒤로, 고객들이 모든 페이지에서 데이터베이스 에러를 봐요 …" |
| 🟢 e2 | "오늘 아침 로드밸런서를 업데이트한 뒤로 쇼핑몰 모든 페이지에 502 에러가 떠요. …" |
| 🟡 n1 | "쇼핑몰을 새로고침하면 두 번에 한 번꼴로 실패해요 …" |
| 🟡 n2 | "edge1이 09:00부터 계획된 점검에 들어갔는데 … 그 뒤로 고객에게 쇼핑몰 전체가 안 열려요. …" |
| 🔴 h1 | "처음엔 데이터베이스 에러가 뜨더니, 쇼핑몰 서버 1이 응답을 멈췄고, 이제는 아무것도 안 돼요. …" |

## 고정된 부분과 랜덤인 부분

| 부분 | 고정 / 랜덤 |
|---|---|
| 회사 구조 | 고정 |
| 장애 종류 | 고정 |
| IP 대역, 호스트 이름, 고장 위치 | 랜덤 (시드) |
