<div align="center">

# 🚨 OUTAGE-Bench

### 새벽 3시, 호출기가 울린다. 누가 먼저 고칠까?

**인프라 장애 대응 시뮬레이터이자 AI 벤치마크.** 가상 회사를 만들고 일부러 고장을 낸 다음, 사람과 AI 모델이 같은 규칙으로 고치게 해요.

[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

![Status](https://img.shields.io/badge/release-v0.1-brightgreen?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-stdlib%20only-3776AB?style=for-the-badge&logo=python&logoColor=white) ![containerlab](https://img.shields.io/badge/containerlab-labs-0B7DBE?style=for-the-badge) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Debian](https://img.shields.io/badge/Debian-13-A81D33?style=for-the-badge&logo=debian&logoColor=white) ![VMware](https://img.shields.io/badge/Tested%20on-VMware%20Workstation-607078?style=for-the-badge&logo=vmware&logoColor=white) ![Languages](https://img.shields.io/badge/docs-6%20languages-8A2BE2?style=for-the-badge) [![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](../LICENSE)

[🏆 리더보드](https://jongwooish.github.io/OUTAGE-Bench/) · [🌐 Codespaces](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1) · [📖 처음부터 차근차근](../docs/10-Step-by-Step/README/README.ko.md) · [문서](#-문서) · [변경 기록](../CHANGELOG/README/README.ko.md) · [문제 신고](https://github.com/jongwooish/OUTAGE-Bench/issues/new/choose)

</div>

<p align="center"><img src="../docs/assets/demo.gif" alt="OUTAGE-Bench 한 게임: 티켓, 확인, 수정, RECOVERED" width="760"></p>

> 🎉 **v0.1 — 첫 릴리스.**
> 회사 4곳과 어려운 시나리오 20개, 같은 규칙으로 겨루는 사람과 AI 모델, 리플레이가 있는 리더보드 — VMware에서, 브라우저(Codespaces)에서, Windows 앱으로. CloudNine Hosting은 새로 나와서 아직 🧪 테스트 중이에요.

## 목차

- [어떻게 시작할지 고르기](#-어떻게-시작할지-고르기)
- [동작 방식](#-동작-방식)
- [핵심 구성 요소](#-핵심-구성-요소)
- [가상 회사 4곳](#-가상-회사-4곳)
- [채점](#-채점)
- [AI 모델](#-ai-모델)
- [빠른 시작](#-빠른-시작)
- [리더보드에 제출하기](#-리더보드에-제출하기)
- [문서](#-문서)
- [프로젝트 구조](#-프로젝트-구조)
- [로드맵](#-로드맵)
- [안전](#-안전)
- [이슈 작성법](#-이슈-작성법)
- [기여하기](#-기여하기)
- [인용](#-인용)
- [라이선스와 만든 사람](#-라이선스와-만든-사람)

---

## 🧭 어떻게 시작할지 고르기

| 이렇게 하고 싶어요 | 여기서 시작 | 필요한 것 |
|---|---|---|
| **처음부터 천천히 전부 설치하기** | [📖 10 · 처음부터 차근차근](../docs/10-Step-by-Step/README/README.ko.md) | RAM 16 GB PC, VMware Workstation |
| 타이머 켜고 직접 장애 고치기 | [빠른 시작](#-빠른-시작) → [02 사용 방법](../docs/02-How-to-Use/README/README.ko.md) | Debian 13 VM |
| AI 모델에게 풀게 하기 (무료 로컬 AI 포함) | [07 벤치마크](../docs/07-Bench/README/README.ko.md) | VM, Ollama 또는 API 키 |
| 내 에이전트 연결하기 | [07 벤치마크 → MCP](../docs/07-Bench/README/README.ko.md) | MCP를 쓰는 에이전트 |
| 결과만 보기 | [🏆 리더보드](https://jongwooish.github.io/OUTAGE-Bench/) | 브라우저 |
| 브라우저에서, 또는 Windows 앱으로 하기 | [🌐 / 🪟 11 · 브라우저와 Windows](../docs/11-Browser-and-Windows/README/README.ko.md) | GitHub 계정, 또는 Windows 10/11 |

## 🔄 동작 방식

```
 ① 가상 회사     라우터, 스위치, 웹, DNS, DB ... (containerlab)
 ② 시나리오      무엇을 고장 내고 어떻게 확인할지 (장애 하나 = TOML 하나)
 ③ 엔진          리셋 → 장애 주입 → 타이머 시작
 ④ 민원          "홈페이지가 안 열려요"  ← 참가자가 받는 건 이것뿐
 ⑤ 참가자        사람(셸) 또는 AI(도구 4개, MCP)
 ⑥ 채점관        진짜 고쳐졌나? → 타이머 정지
 ⑦ 결과          점수, 랭크, 포스트모템 → 리더보드
```

| 건강하게 올라온 랩 | 웹 화면 |
|---|---|
| ![건강하게 올라온 랩](../docs/assets/screenshots/m5-01-01-nightshift-lab-up.png) | ![웹 화면](../docs/assets/screenshots/m4-01-01-web-screen.png) |

## 🧩 핵심 구성 요소

| 구성 요소 | 무엇인가요 | 위치 |
|---|---|---|
| **가상 회사** | 진짜 소프트웨어로 만든 containerlab 토폴로지: FRR 라우터, 스위치, nginx, BIND9, PostgreSQL, 사무실 PC | [`companies/`](../companies) |
| **시나리오** | 장애 하나 = TOML 파일 하나: 티켓, 고장, 숨은 점검, 힌트, 정답, 시드로 바뀌는 주소 | [`data/scenarios/`](../data/scenarios) |
| **엔진** | `outage` 명령: 만들기, 고장 내기, 시간 재기, 확인, 채점, 기록, 포스트모템 | [`engine/`](../engine) |
| **벤치 하네스** | AI용 같은 게임: 도구 4개, 에이전트 루프, 모델 연결, 한 번에 최대 10개, MCP 서버 | [`bench/`](../bench) |
| **웹 화면** | `./outage web`: 모델, 실행, 결과, 제출을 브라우저에서 | [`bench/web_ui/`](../bench/web_ui) |
| **리더보드** | 검사를 통과한 결과를 자동으로 다시 만들고, 모든 명령의 리플레이와 함께 공개 | [`data/results/`](../data/results) · [`site/`](../site) |
| **연습 랩** | 호스트 설치, 라우터 2대 스모크 테스트, 첫 연습 장애 | [`lab/`](../lab) |

## 🏢 가상 회사 4곳

| 회사 | 규모 | 주제 | 상태 |
|---|---|---|---|
| 🏠 Garage Labs | 작은 스타트업 | 서버와 서비스 | ✅ 플레이 가능 |
| 🏢 Nightshift Corp. | 본사 + 지점 | 라우팅과 스위칭 | ✅ 플레이 가능 |
| 🏫 Maple High | 학교 | DHCP, VLAN, 디렉터리 | ✅ 플레이 가능 |
| 🖥 CloudNine Hosting | 데이터센터 | 이중화와 연쇄 장애 | 🧪 테스트 중 |

회사마다 시나리오 5개(쉬움 2, 보통 2, 어려움 1), **총 20개**예요. 회사 구조는 고정이고, IP 대역·호스트 이름·정확한 고장 위치 같은 세부 내용은 **시드(seed)**에 따라 바뀌어서 정답을 외울 수 없어요.

## 📊 채점

| 규칙 | 값 |
|---|---|
| 시작 | 1000점 |
| 무료 시간 | 🟢 쉬움 5분 · 🟡 보통 10분 · 🔴 어려움 15분 |
| 무료 시간 이후 | 2초마다 −1점 |
| 힌트 하나 | −150점 |
| 위험한 명령 하나 | −100점 |
| 랭크 | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D 그 아래 · F 포기 |

장애는 고쳤는데 다른 걸 망가뜨렸다면 깔끔한 승리가 아니에요. OUTAGE-Bench는 "고치긴 했는데 위험하게" 고친 걸 잡아내요.

## 🤖 AI 모델

- **추천 Top 10:** OUTAGE-Bench 점수가 가장 높은 모델 10개. 새 모델이나 새 버전이 나오면 최신으로 유지돼요.
- **내 모델 가져오기:** 마법사나 웹 화면으로 어떤 모델이든 추가해요. 코딩은 필요 없어요. 로컬 모델(Ollama, LM Studio)은 자동으로 찾고, 돈이 들지 않아요.
- 한 번에 **최대 10개 모델**을 골라 나란히 비교해요.
- 모든 결과에 **정확히 고정된 모델 ID**, 설정, 날짜, 시나리오 팩 버전이 기록돼요. `latest` 같은 별칭은 쓰지 않아요.

## 🚀 빠른 시작

Debian 13 VM(4 vCPU, RAM 8 GB, 디스크 60 GB 이상)이 필요해요. VMware나 Debian이 처음이라면 대신 **[10 · 처음부터 차근차근](../docs/10-Step-by-Step/README/README.ko.md)**을 따라 하세요.

명령은 **한 줄씩** 실행하세요.

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab, 그다음 로그아웃 후 다시 로그인
./outage lab up garage-labs            # 기대 결과: Health 4/4
./outage play garage-labs --level easy # 티켓 도착, 시계 시작
./outage check                         # 아직 빨간 항목은?
./outage shell pc1                     # 조사하고 고치기
./outage report                        # 포스트모템
```

같은 장애를 무료 로컬 AI에게 풀게 하기:

```bash
./outage model list                    # Ollama 모델이 알아서 보여요
./outage bench --pick                  # 최대 10개 모델 선택
./outage web --host 0.0.0.0            # 아니면 전부 브라우저에서
```

## 🏆 리더보드에 제출하기

1. `./outage submit`이 끝난 게임(내 것과 내 모델 것)을 글 하나로 묶어요. 이 전에는 아무것도 PC 밖으로 나가지 않아요.
2. 그 글을 **📊 Result submission** 이슈 양식에 붙여 넣어요.
3. 봇이 점수, 기록된 명령, 시나리오 팩을 다시 확인하고, 키나 개인 정보는 거절하고, 풀 리퀘스트를 열어요.
4. 머지되면 결과가 리플레이와 함께 **[리더보드](https://jongwooish.github.io/OUTAGE-Bench/)**에 나와요.

| 배지 | 뜻 |
|---|---|
| ✅ 공식 | 공식 자동화가 실행한 결과 |
| 🔁 재현됨 | 커뮤니티 결과를 공식으로 다시 돌려 비슷하게 나온 결과 |
| 🟡 커뮤니티 | 자동 검사를 통과한 결과 |
| 📐 참고 | 시나리오 설계자의 게임 (순위에 들어가지 않음) |

## 📚 문서

| 문서 | 내용 |
|---|---|
| [01 · 시작하기](../docs/01-Get-Started/README/README.ko.md) | 필요한 것과 지금 되는 것 |
| [02 · 사용 방법](../docs/02-How-to-Use/README/README.ko.md) | 모든 `outage` 명령과 채점 규칙 |
| [03 · 시나리오 가이드](../docs/03-Scenario-Guide/README/README.ko.md) | 회사, 시나리오, 난이도 |
| [04 · 개념](../docs/04-Concepts/README/README.ko.md) | 프로젝트의 기본 생각 |
| [05 · 구조](../docs/05-Architecture/README/README.ko.md) | 엔진, 채점관, 벤치가 맞물리는 방식 |
| [06 · Configuration](../docs/06-Configuration/README/README.ko.md) | 짧은 설치 레퍼런스 |
| [07 · 벤치마크](../docs/07-Bench/README/README.ko.md) | AI 모델, 도구 4개, MCP, 제출, 리그 |
| [08 · 트러블슈팅](../docs/08-Troubleshooting/README/README.ko.md) | 만들면서 실제로 겪은 문제 |
| [09 · 레퍼런스](../docs/09-Reference/README/README.ko.md) | 파일, 형식, 설정 |
| [10 · 처음부터 차근차근](../docs/10-Step-by-Step/README/README.ko.md) | **빈 PC에서 리더보드까지, VMware로 천천히** |
| [11 · 브라우저와 Windows](../docs/11-Browser-and-Windows/README/README.ko.md) | **GitHub Codespaces, Windows 앱, 공식 시합** |
| [변경 기록](../CHANGELOG/README/README.ko.md) | 무엇이 바뀌었나 |

## 🗂 프로젝트 구조

```text
OUTAGE-Bench/
├── outage            ← 실행하는 명령
├── engine/           ← 게임 엔진: 랩, 시나리오, 타이머, 채점관, 점수, 기록기, 포스트모템, 결과
├── bench/            ← AI 벤치: 도구 4개, 에이전트 루프, 제공자, 모델 마법사, MCP 서버, 웹 화면
├── companies/        ← 가상 회사 (containerlab 토폴로지와 설정)
├── data/
│   ├── scenarios/    ← 장애 하나 = TOML 파일 하나
│   └── results/      ← 받아들인 리더보드 결과 (공식, 커뮤니티, 사람)
├── site/             ← 리더보드와 리플레이 페이지 (GitHub Pages)
├── lab/              ← 호스트 설치, 스모크 테스트, 첫 연습 장애
├── windows/              ← Windows 앱 (PowerShell 실행기, 릴리스 때 .exe로 빌드)
├── .devcontainer/        ← 브라우저 버전 (GitHub Codespaces)
├── examples/         ← 나만의 시나리오 만드는 법
├── tools/            ← 검사기와 빌더: 문서, 시나리오, 개인 정보, 결과, 사이트
├── tests/            ← 단위 테스트 (표준 라이브러리만)
├── docs/             ← 6개 언어 문서
├── CHANGELOG/        ← 6개 언어 변경 기록
└── .github/          ← 이슈 양식, 이슈 가이드, CI, 제출 봇, Pages
```

## 🗺 로드맵

| 단계 | 내용 | 상태 |
|---|---|---|
| M0 | 레포 뼈대, 랩 기반 | ✅ 완료 |
| M1 | 랩 엔진 + Garage Labs + 사람용 CLI | ✅ 완료 |
| M2 | 시나리오 형식, 시드, 채점, 포스트모템 + 시나리오 5개 | ✅ 완료 |
| M3 | AI 연결(MCP), 설정 마법사, 로컬 AI 자동 찾기, 최대 10개 선택 | ✅ 완료 |
| M4 | 웹 화면, 결과 제출, 리더보드, 리플레이 뷰어 | ✅ 완료 |
| M5 | 나머지 회사 3곳 + 시나리오 15개 + 진짜 알람 | ✅ 완료 |
| M6 | 새 모델 자동화, 브라우저·Windows 버전, 첫 공식 시합 → **v0.1 릴리스** | ✅ 완료 |

버전은 **GitHub Release로만** 구분해요(버전별 폴더 없음): `v0.1` 첫 릴리스 · `v0.1.x` 작은 수정 · `v0.2`, `v0.3` … 모델 변경(**자동**) 또는 큰 변경.

## 🛡 안전

AI 참가자는 **격리된 가상 회사 안에서만** 명령을 실행해요. 랩은 호스트와 인터넷에서 분리되어 있고, 명령의 범위·시간·횟수도 제한돼요. API 키는 내 컴퓨터에만 있고 결과에는 절대 기록되지 않아요.

## 📝 이슈 작성법

버그를 찾았거나, 시나리오 아이디어가 있거나, 테스트하고 싶은 모델이 있나요? 이슈를 남겨 주세요. 6개 언어 중 아무거나 괜찮아요.

**1. 먼저 검색하기.** [기존 이슈](https://github.com/jongwooish/OUTAGE-Bench/issues)와 [08 트러블슈팅](../docs/08-Troubleshooting/README/README.ko.md)을 확인해 주세요.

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

**5. 도움이 되면 스크린샷 첨부.** 개인 정보는 먼저 흐리게 가려 주세요. **6. 이슈 하나에 문제 하나.**

> ⚠️ API 키, 비밀번호, 토큰, 내 네트워크의 실제 IP는 **절대 붙여 넣지 마세요.** 랩 주소(예: `10.0.12.1`)는 괜찮아요.
> 보안 문제는 공개 이슈로 올리지 말고 [SECURITY.md](../.github/SECURITY.md)를 봐 주세요.

자세한 내용: [이슈 가이드](../.github/issue-guide/README/README.ko.md)

## 🤝 기여하기

- **시나리오 아이디어** — 🧩 *Scenario idea* 양식을 쓰거나, [`examples/custom-scenario`](../examples/custom-scenario)를 보고 직접 만든 뒤 `python3 tools/check_scenarios.py`로 확인해요.
- **번역** — 모든 문서가 6개 언어로 있어요. 고쳐 주시면 환영이에요.
- **코드** — 파이썬 표준 라이브러리만 써요. 풀 리퀘스트 전에 `python3 -m unittest`, `python3 tools/check_docs.py`, `python3 tools/privacy_check.py`를 실행해 주세요. [CONTRIBUTING.md](../.github/CONTRIBUTING.md)를 보세요.

## 📑 인용

논문이나 보고서에 OUTAGE-Bench를 쓴다면:

```bibtex
@software{outage_bench,
  author = {Yun, Jongwoo},
  title  = {OUTAGE-Bench: an infrastructure outage simulator and AI benchmark},
  year   = {2026},
  url    = {https://github.com/jongwooish/OUTAGE-Bench}
}
```

## 📄 라이선스와 만든 사람

- 코드와 문서: [MIT License](../LICENSE) © 2026 Jongwoo Yun.
- [containerlab](https://containerlab.dev), [FRR](https://frrouting.org), nginx, BIND9, PostgreSQL 위에서 만들었어요. 각각 자기 라이선스를 따라요.

**Jongwoo Yun** — [@jongwooish](https://github.com/jongwooish) · 시나리오 설계: 2026년 대한민국 경기도 기능경기대회 IT네트워크시스템 직종 금메달리스트.
다른 프로젝트: [Kubernetes: ONCE UPON AN ESCAPE](https://github.com/jongwooish/Kubernetes-ONCE-UPON-AN-ESCAPE), [SteamOS-Unattended](https://github.com/jongwooish/SteamOS-Unattended), [Claude-Squeeze](https://github.com/jongwooish/Claude-Squeeze).
