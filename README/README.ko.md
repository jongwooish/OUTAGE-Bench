[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 🚨 OUTAGE-Bench

### 새벽 3시, 호출기가 울린다. 누가 먼저 고칠까?

> 🚧 **개발 중 — v0.1 준비 중입니다.**
> 지금은 Garage Labs(어려운 시나리오 5개)를 직접 풀고, AI 모델에게 같은 장애를 풀게 하고, 결과를 리더보드에 제출할 수 있어요. 아래 **빠른 시작**을 보세요.

🏆 **리더보드:** [https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)

**OUTAGE-Bench**는 **인프라 장애 대응 시뮬레이터이자 AI 벤치마크**예요.
가상 회사 네트워크를 만들고 **일부러 고장을 낸 다음**, 사람과 AI 모델이 같은 조건에서 고치게 해요.

- 🧑‍💻 **사람에게는:** 당직 연습장 — 타이머, 점수, 랭크, 자동 포스트모템
- 🤖 **AI에게는:** 시험지 — 모든 모델에 같은 민원, 같은 도구, 같은 채점관, 그리고 공개 리더보드

## 🧭 동작 방식

```
 ① 가상 회사     라우터, 스위치, 웹, DNS, DB ... (containerlab)
 ② 시나리오      무엇을 고장 내고 어떻게 확인할지 (장애 하나 = YAML 하나)
 ③ 엔진          리셋 → 장애 주입 → 타이머 시작
 ④ 민원          "홈페이지가 안 열려요"  ← 참가자가 받는 건 이것뿐
 ⑤ 참가자        사람(SSH) 또는 AI(MCP 도구 4개)
 ⑥ 채점관        진짜 고쳐졌나? → 타이머 정지
 ⑦ 결과          점수, 랭크, 포스트모템 → 리더보드
```

## 🏢 가상 회사 4곳

| 회사 | 규모 | 주제 |
|---|---|---|
| 🏠 Garage Labs | 작은 스타트업 | 서버와 서비스 |
| 🏢 Nightshift Corp. | 본사 + 지점 | 라우팅과 스위칭 |
| 🏫 Maple High | 학교 | DHCP, VLAN, 디렉터리 |
| 🖥 CloudNine Hosting | 데이터센터 | 이중화와 연쇄 장애 |

회사마다 시나리오 5개(쉬움 2, 보통 2, 어려움 1), **총 20개**예요. 회사 구조는 고정이고, IP 대역·호스트 이름·정확한 고장 위치 같은 세부 내용은 **시드(seed)**에 따라 바뀌어서 정답을 외울 수 없어요.

## 📊 채점

✅ 복구 여부 · ⏱ 시간 · 🔍 명령 횟수 · ⚠️ **위험 행동**(감점) · 🧠 원인 정확도 · 💰 문제당 비용(AI)

장애를 고치면서 다른 걸 망가뜨렸다면 깔끔한 승리가 아니에요. OUTAGE-Bench는 "고쳤지만 위험했다"를 잡아내요.

## 🤖 AI 모델

- **추천 Top 10:** OUTAGE-Bench 점수 상위 10개 모델. 새 모델이나 새 버전이 나오면 자동으로 갱신돼요.
- **내 모델 추가:** 마법사나 웹 화면으로 어떤 모델이든 추가할 수 있어요. 코딩은 필요 없어요. 로컬 AI(Ollama, LM Studio)는 자동으로 찾아요.
- 한 번에 **최대 10개 모델**을 골라서 나란히 비교해요.
- 모든 결과에 **고정된 정확한 모델 ID**, 설정, 날짜, 시나리오 팩 버전이 기록돼요. `latest` 같은 별명은 쓰지 않아요.

## 🚀 빠른 시작 (지금 가능)

VMware Workstation과 Debian 13 VM(4 vCPU, 8 GB RAM, 60 GB 디스크 이상)이 필요해요.

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab
# 로그아웃했다가 다시 로그인한 뒤:
bash lab/02-smoke-test/deploy.sh        # 가상 라우터 2대
bash lab/02-smoke-test/verify.sh        # 기대 결과: PASS 6 / FAIL 0
bash lab/03-first-outage/break.sh       # 첫 장애
```

그다음 첫 가상 회사를 만들고 플레이해요.

```bash
./outage lab up garage-labs            # 기대 결과: Health 4/4
./outage play garage-labs --level easy # 티켓 도착
./outage check                         # 고쳐졌나?
```

단계별 안내: [Configuration](../docs/06-Configuration/README/README.ko.md)

## 🗺 로드맵

| 단계 | 내용 | 상태 |
|---|---|---|
| M0 | 레포 뼈대, 랩 기반 | ✅ 완료 |
| M1 | 랩 엔진 + Garage Labs + 사람용 CLI | ✅ 완료 |
| M2 | 시나리오 형식, 시드, 채점, 포스트모템 + 시나리오 5개 | ✅ 완료 |
| M3 | AI 연결(MCP), 설정 마법사, 로컬 AI 자동 찾기, 최대 10개 선택 | 🟢 진행 중 |
| M4 | 웹 화면, 결과 제출, 리더보드, 리플레이 뷰어 | 🟢 진행 중 |
| M5 | 나머지 회사 3곳 + 시나리오 15개 + 진짜 알람 | ⬜ |
| M6 | 새 모델 자동화, 첫 공식 시합 → **v0.1 릴리스** | ⬜ |

## 🏷 버전

버전은 **GitHub Release로만** 구분해요. (버전별 폴더 없음)

- `v0.1` — 모든 기능을 담은 첫 릴리스
- `v0.1.1`, `v0.1.2` … — 작은 수정
- `v0.2`, `v0.3` … — 모델 변경(**자동**) 또는 큰 변경

## 📚 문서

| | |
|---|---|
| [01 시작하기](../docs/01-Get-Started/README/README.ko.md) | [06 Configuration](../docs/06-Configuration/README/README.ko.md) |
| [02 사용 방법](../docs/02-How-to-Use/README/README.ko.md) | [07 벤치마크](../docs/07-Bench/README/README.ko.md) |
| [03 시나리오 가이드](../docs/03-Scenario-Guide/README/README.ko.md) | [08 트러블슈팅](../docs/08-Troubleshooting/README/README.ko.md) |
| [04 개념](../docs/04-Concepts/README/README.ko.md) | [09 레퍼런스](../docs/09-Reference/README/README.ko.md) |
| [05 구조](../docs/05-Architecture/README/README.ko.md) | [변경 기록](../CHANGELOG/README/README.ko.md) |

## 🛡 안전

AI 참가자는 **격리된 가상 회사 안에서만** 명령을 실행해요. 랩은 호스트와 인터넷에서 분리되어 있고, 명령의 범위·시간·횟수도 제한돼요.

## 👤 만든 사람

시나리오 설계: **Jongwoo Yun** — 2026년 대한민국 경기도 기능경기대회 IT네트워크시스템 직종 금메달리스트

## 📄 라이선스

[MIT](../LICENSE)

## 📝 이슈 작성법

버그를 찾았거나, 시나리오 아이디어가 있거나, 테스트하고 싶은 모델이 있나요? 이슈를 남겨 주시면 큰 도움이 돼요.

**1. 먼저 검색하기.** [기존 이슈](https://github.com/jongwooish/OUTAGE-Bench/issues)에 이미 같은 내용이 있는지 확인해 주세요.

**2. 알맞은 양식 고르기.** **Issues → New issue**에서 하나를 골라요.

| 양식 | 이럴 때 |
|---|---|
| 🐞 Bug report | 문서대로 했는데 동작하지 않을 때 |
| 🧩 Scenario idea | 장애 시나리오를 제안하고 싶을 때 |
| 🤖 Model test request | 테스트하고 싶은 모델이 있지만 직접 돌릴 수 없을 때 |
| 📊 Result submission | 벤치마크 결과를 리더보드에 올리고 싶을 때 |
| 🧑‍💻 Human record | 내 기록을 사람 리그에 올리고 싶을 때 |

**3. 제목은 알아보기 쉽게.** `[영역] 무슨 일이 있었나` — 예: `[lab/02-smoke-test] verify.sh에서 OSPF가 Full이 안 됨`

**4. 다시 재현할 수 있는 정보 적기** (버그일 때):
- 실행한 명령과 에러 메시지 **전체** (스크린샷만 말고 텍스트도 복사해 주세요)
- 원래 어떻게 될 거라고 예상했는지
- 환경 정보:

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. 도움이 되면 스크린샷 첨부.** 개인 정보는 먼저 흐리게 가려 주세요.

**6. 이슈 하나에 문제 하나.** 서로 다른 문제 두 개 → 이슈 두 개.

> ⚠️ API 키, 비밀번호, 토큰, 내 네트워크의 실제 IP는 **절대 붙여 넣지 마세요.** 랩 주소(예: `10.0.12.1`)는 괜찮아요.
> 보안 문제는 공개 이슈로 올리지 말고 [SECURITY.md](../.github/SECURITY.md)를 봐 주세요.

자세한 내용: [이슈 가이드](../.github/issue-guide/README/README.ko.md)
