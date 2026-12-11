[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 07 · 벤치마크

> AI 벤치마크를 이제 쓸 수 있어요. 모델을 추가하고 최대 10개를 골라서, 사람이 푸는 것과 같은 장애를 풀게 해요.

## 빠르게 시작하기

```bash
./outage model add                       # wizard: provider, key, model
./outage model list                      # recommended, yours, local
./outage bench --pick                    # tick up to 10 models
./outage bench --model "Claude Opus 5.5" --scenario e1 --seeds 1,2,3
./outage mcp                             # for agents that speak MCP
```

**로컬 AI (키 없음):** 같은 PC에서 Ollama나 LM Studio를 켜 두면 그 모델들이 목록에 저절로 나타나요.

## 도구 4개

모델이 받는 건 도구 4개뿐이에요. 호스트 셸도 인터넷도 없어요.

| 도구 | 하는 일 |
|---|---|
| `read_ticket` | 티켓, 회사, 노드 목록 |
| `read_alerts` | 실패한 헬스 체크 목록. 실패가 없으면 복구된 것이고 시계가 멈춰요 |
| `run_command` | 노드 하나에서 셸 명령 하나 실행 (기록되고, 위험한 명령은 감점) |
| `submit_report` | 원인과 해결 방법 제출. 게임이 끝나요 |

사람, API 모델, MCP 에이전트 모두 같은 규칙, 같은 기록기, 같은 점수로 겨뤄요.

## 제한과 결과

- 한 판에 도구 호출 60번, 30분 (`--max-steps`, `--max-minutes`), 명령 하나에 60초.
- 판마다 JSON 결과가 `.outage/bench/results/`에, 전체 대화 기록이 `.outage/bench/logs/`에 남아요. 제출하기 전까지는 내 PC에만 있어요.
- 결과에는 모델 ID, 주소, 설정, 시드, 시나리오 팩 해시, 복구 여부, 시간, 점수, 단계 수, 위험 명령, 토큰이 기록돼요.
- 키는 환경 변수(`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` …)에서 읽어요. 마법사에 붙여 넣은 키는 나만 읽을 수 있는 `~/.config/outage-bench/secrets.json`에 저장되고, 레포에는 절대 들어가지 않아요.

## MCP 에이전트

```bash
./outage play garage-labs --level hard    # 게임 시작
./outage mcp                              # 에이전트를 이 명령에 연결 (stdio)
```

서버가 게임까지 시작하게 할 수도 있어요: `./outage mcp --play garage-labs --level hard`

## 결과 제출과 리더보드

끝난 게임은 내가 푼 것이든 모델이 푼 것이든 모두 내 PC의 `.outage/results/`에 남아요. 직접 보내기 전에는 아무것도 전송되지 않아요.

1. `./outage submit` (또는 `./outage web`의 **제출 파일 만들기** 버튼)이 결과를 하나하나 검사한 뒤 텍스트 하나로 묶어요.
2. GitHub에서 **📊 Result submission** 이슈 양식을 열고 텍스트 전체를 붙여 넣어요.
3. 봇이 다시 검사한 뒤 PR을 만들어요. 관리자가 머지해요.
4. 리더보드가 자동으로 갱신돼요: **[https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)** (실행한 명령을 다시 보는 리플레이 포함)

모든 결과는 받아들이기 전에 다시 검사해요. 점수는 결과 안의 숫자로 다시 계산하고, 위험 명령 수는 기록된 명령으로 다시 세고, 시나리오 팩이 같아야 하며, 키·토큰·개인 폴더 경로·공인 IP가 있으면 거절해요. 제출자로는 GitHub 아이디가 표시되고, 사람 리그에서는 그게 내 이름이에요.

## 리그

| 리그 | 비교 대상 |
|---|---|
| 🧠 모델 리그 (메인) | 같은 도구와 규칙을 받은 모델들 |
| 🧑‍💻 사람 리그 | 사람 — AI 점수를 해석하는 기준선 |
| 🛠 에이전트 리그 (나중에) | 코딩 에이전트 같은 제품 전체, MCP로 연결 |

시나리오 설계자 본인의 기록은 정답을 이미 알고 있으므로 *참고 기록*으로 표시해요.

## 추천 Top 10

- **OUTAGE-Bench 점수 상위 10개** 모델이에요.
- 목록에 있는 모델의 새 버전이 나오면 이전 버전과 교체돼요.
- 새 모델은 점수가 10등 안에 들면 들어오고, 11등이 빠져요. 아니면 결과만 기록돼요.
- 이전 결과는 절대 삭제하지 않아요.

## 모델 고르기

- 추천 Top 10에서 체크하고 내 모델을 추가해요 — **한 번에 최대 10개**.
- 키는 고른 모델의 회사 것만 물어봐요. OpenRouter 키 하나로 전부 쓸 수도 있어요.
- 로컬 AI(Ollama, LM Studio)는 키가 필요 없어요.
- 시작 전에 예상 판 수를 보여 줘요.

## 버전 고정

- 버전이나 날짜가 박힌 고정 ID만 써요. `latest` 같은 별명은 실제 ID로 바꿔서 기록해요.
- 결과마다 기록: 회사, 모델 ID, 설정, 연결 경로, 날짜, OUTAGE-Bench 버전, 시나리오 팩(+해시), 시드, 회사, 시나리오, 점수
- 점수는 같은 시나리오 팩끼리만 비교해요.

## 새 모델 자동화

```
매일 감지 → 분류(새 버전 / 새 모델) → PR
→ 관리자 승인 → 시험 가동(쉬운 문제 3개) → 본 시합
→ Top 10 갱신 → 마이너 버전 +1 → 6개국어 변경 기록 → 릴리스 → 리더보드
```

## 신뢰 배지

| 배지 | 의미 |
|---|---|
| ✅ 공식 | 공식 자동화로 돌린 결과 |
| 🔁 재현됨 | 커뮤니티 결과를 공식으로 다시 돌려 비슷하게 나온 것 |
| 🟡 커뮤니티 | 자동 검사는 통과했지만 아직 재현하지 않은 것 |
