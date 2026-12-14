[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 02 · 사용 방법

> 🚧 *예정*으로 표시된 명령은 v0.1 개발 중에 추가돼요. 모든 명령은 저장소 폴더(`~/OUTAGE-Bench`)에서 **한 줄씩** 실행하세요.

## 지금 사용 가능 — `outage` 명령

| 명령 | 하는 일 |
|---|---|
| `./outage list` | 회사와 시나리오 목록 (티켓만 보여 주고 원인은 숨김) |
| `./outage lab up [company]` | 가상 회사를 만들고 정상 상태가 될 때까지 대기 |
| `./outage lab down` · `lab reset` · `lab status` | 삭제 · 깨끗하게 다시 만들기 · 상태 보기 |
| `./outage play <company> --level easy\|normal\|hard` | 회사를 초기화하고 그 난이도의 장애를 넣은 뒤 티켓 표시 |
| `./outage play <company> --scenario e1 --seed 42` | 정해진 시나리오 하나를 플레이. 같은 시드면 같은 게임 |
| `./outage check` | 채점관에게 복구 여부 확인 (아직 빨간 체크 이름 표시) |
| `./outage hint` | 다음 힌트 보기 (하나에 −150점) |
| `./outage giveup` | 게임을 끝내고 원인 보기 |
| `./outage report` | 마지막으로 끝난 게임의 포스트모템 보기 |
| `./outage shell <node>` | 노드에 셸 열기 (pc1, gw, sw, web, dns, db) |
| `./outage run <node> <명령>` | 노드에서 명령 하나 실행 (기록됨) |
| `./outage status` | 현재 게임 상태 보기 |
| `./outage model add` · `model list` · `model remove --name <이름>` | 마법사로 AI 모델 추가(코딩 없음), 목록 보기, 삭제 |
| `./outage bench --pick` | 최대 10개 모델을 골라 플레이시키기 |
| `./outage bench --model <이름> --scenario e1 --seeds 1,2,3` | 정한 모델, 시나리오, 시드로 실행 |
| `./outage mcp` | 외부 에이전트용으로 도구 4개를 MCP로 제공 |
| `./outage web` | 웹 화면: 모델, 실행, 결과, 제출 (VM을 돌리는 PC에서 열려면 `--host 0.0.0.0`) |
| `./outage submit` | 끝난 게임을 리더보드 제출용으로 묶기 (`--list`로 먼저 확인) |

### 점수

| 규칙 | 값 |
|---|---|
| 시작 | 1000점 |
| 감점 없는 시간 | 🟢 easy 5분 · 🟡 normal 10분 · 🔴 hard 15분 |
| 그 이후 | 2초마다 −1점 |
| 힌트 하나 | −150점 |
| 위험한 명령 하나 | −100점 |
| 등급 | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D 그 아래 · F 포기 |

게임 중에 랩을 다시 만들면(`lab up` / `lab reset`) 그 판은 무효예요.

`./outage shell`이나 `./outage run`으로 실행한 명령은 포스트모템 타임라인에 기록돼요. 게임마다 시드로 IP 대역과 도메인이 바뀌어요. 같은 게임을 다시 하려면 `--seed`를 쓰세요.

## 게임 화면

민원(티켓)이 도착하고, `./outage check`가 아직 빨간 항목을 보여 줘요:

![게임 화면](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

모든 검사가 초록색이 되면 — 시간, 힌트, 점수:

![RECOVERED](../../assets/screenshots/m1-01-07-recovered-score.png)

## 랩 기초 (v0.0)

| 명령 | 하는 일 |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | Docker와 containerlab 설치 |
| `bash lab/02-smoke-test/deploy.sh` | 가상 라우터 2대 시작 |
| `bash lab/02-smoke-test/verify.sh` | 랩 검사 (기대 결과 PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | 랩 삭제 |
| `bash lab/03-first-outage/break.sh` | 연습 장애 시작 |
| `bash lab/03-first-outage/check.sh` | 복구 확인과 걸린 시간 표시 |

## 예정 (v0.1)

| 명령 | 하는 일 |
|---|---|
| `outage play --random` | 랜덤 출동: 어떤 회사, 어떤 장애인지 모르고 시작 |
