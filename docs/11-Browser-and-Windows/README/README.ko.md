[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 11 · 브라우저 버전과 Windows 버전

OUTAGE-Bench는 진짜 리눅스 서버를 고장 내기 때문에 어딘가에서는 꼭 리눅스가 돌아가야 해요. 두 버전은 그 리눅스를 가장 편한 곳에 둬요.

| 버전 | 리눅스가 도는 곳 | 필요한 것 | 이럴 때 좋아요 |
|---|---|---|---|
| 🌐 **브라우저** (GitHub Codespaces) | GitHub의 클라우드 머신 | GitHub 계정과 브라우저 | 5분 만에 아무 컴퓨터에서나 해 보기 |
| 🪟 **Windows 앱** | 내 PC의 WSL 2 | Windows 10/11, 가상화 켜기, 처음 한 번 관리자 권한 | 내 PC에서 오프라인으로 하기 |
| 🖥 VMware (기존 방식) | 내 PC의 VM | [10 · 처음부터 차근차근](../../10-Step-by-Step/README/README.ko.md) 참고 | 모든 걸 직접 다루기, 스냅샷 |

게임, 점수, 리더보드는 어느 버전이든 똑같아요.

---

## 🌐 브라우저 버전 (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1)

1. 위 버튼(README에도 있어요)을 누르고 GitHub에 로그인해요.
2. 추천 머신(4코어)을 그대로 두고 **Create codespace**를 눌러요. 처음에는 몇 분 걸리고, 브라우저 안에 VS Code가 열려요.
3. 아래쪽 터미널에 짧은 안내가 나와요. 한 줄씩 실행하세요.

```bash
./outage lab up garage-labs
```

```bash
./outage play garage-labs --level easy
```

4. **웹 화면:** `./outage web --host 0.0.0.0`을 실행하고, **PORTS** 탭에서 **8765** 포트 옆 지구본을 누른 뒤, 주소 끝에 터미널에 나온 `?token=...`을 붙여요.

**비용.** Codespaces 요금은 이 프로젝트가 아니라 *내* GitHub 계정에 붙어요. 개인 계정에는 매달 무료 코어 시간과 저장 공간이 있고, 다 쓰면 지출 한도를 따로 정하지 않는 한 다음 달까지 멈출 뿐이에요. 쉴 때는 codespace를 멈추세요(*Codespaces → … → Stop*). 4코어 머신은 1시간에 코어 4시간을 써요.

**제한.** Codespaces는 중첩 가상화가 없지만 OUTAGE-Bench에는 필요 없어요. VLAN을 쓰는 회사(Nightshift Corp., Maple High)가 codespace에서 정상으로 안 올라오면 클라우드 머신 커널에 모듈이 없는 것일 수 있어요. 그 회사들은 Windows 앱이나 VMware로 하세요.

---

## 🪟 Windows 앱

이 앱은 작은 실행기예요. WSL 2(Windows 안의 리눅스)를 준비하고, 그 안에 Debian, Docker, containerlab을 설치하고, 브라우저로 웹 화면을 열어 줘요. 다시 실행하면 아직 안 된 것만 해요.

1. 최신 [Release](https://github.com/jongwooish/OUTAGE-Bench/releases)에서 **OUTAGE-Bench.exe**를 내려받아요. (스크립트가 좋다면 `OUTAGE-Bench.ps1`도 있어요. 같은 코드예요.)
2. 같은 릴리스의 `SHA256SUMS.txt`와 비교해 확인해요. (PowerShell: `Get-FileHash .\OUTAGE-Bench.exe`)
3. **처음 한 번만:** 오른쪽 클릭 → **관리자 권한으로 실행**. WSL이 없으면 설치하고 Windows가 재시작을 요청해요. 재시작 뒤 앱을 다시 실행해요. (이제부터는 그냥 더블클릭이면 돼요.)
4. Debian, Docker, containerlab이 설치될 때까지 기다려요. (처음엔 5~10분)
5. 브라우저가 `http://localhost:8765/?token=...`, 즉 웹 화면을 열어요. 하는 동안 앱 창은 열어 두고, 닫으면 멈춰요.

**Windows SmartScreen**이 경고할 수 있어요. 앱에 코드 서명이 없어서예요. 체크섬이 릴리스와 같을 때만 *추가 정보 → 실행*을 누르세요.

**웹 화면 대신 명령줄로:**

```powershell
.\OUTAGE-Bench.exe -Shell
```

OUTAGE-Bench 폴더에서 리눅스 셸이 열리고, 다른 가이드의 `./outage` 명령을 그대로 쓸 수 있어요.

**시작 전에 확인:**

| 확인 | 방법 |
|---|---|
| 가상화가 켜져 있나 | 작업 관리자 → 성능 → CPU → *가상화: 사용* |
| 메모리 | RAM 16 GB 권장 (WSL이 랩에 필요한 만큼 써요) |
| 디스크 | 약 20 GB 여유 |

**문제가 생기면**

| 보이는 것 | 할 일 |
|---|---|
| "WSL is not installed yet ... Run as administrator" | 앱을 관리자 권한으로 한 번 실행하고 Windows를 재시작하세요. |
| "Could not install Debian" | BIOS/UEFI에서 가상화를 켜고, 재시작한 뒤 다시 해 보세요. |
| A step failed inside Linux | `OUTAGE-Bench.exe -Shell`로 메시지를 확인하세요. 리눅스 쪽 문제는 [08 트러블슈팅](../../08-Troubleshooting/README/README.ko.md)에 있어요. |
| 브라우저에 아무것도 안 나옴 | 몇 초 더 기다렸다가 새로고침하세요. 주소에 `?token=`이 있어야 해요. |

---

## ✅ 공식 시합 (관리자용)

**official-bench** 워크플로(Actions 탭 → *official-bench* → *Run workflow*)는 GitHub 러너에서 AI 모델이 시나리오를 풀게 하고, 결과를 `data/results/official/`로 넣는 풀 리퀘스트를 열어요. (리더보드 ✅)

- 무료 모델: 워크플로 자체 토큰으로 쓰는 GitHub Models. 목록은 [`bench/official.toml`](../../../bench/official.toml)에 있고, 실행할 때 실제 카탈로그와 대조해요.
- [`bench/roster.toml`](../../../bench/roster.toml)의 유료 모델은 그 키가 Actions secret으로 있을 때만 같이 돌아요. (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` …) 키는 저장소에 절대 들어가지 않아요.
- 매달 한 번 무료 모델로 Garage Labs를 자동으로 돌려요. 대화 기록은 실행마다 30일 동안 첨부돼요.

더 보기: [07 벤치마크](../../07-Bench/README/README.ko.md) · [10 · 처음부터 차근차근](../../10-Step-by-Step/README/README.ko.md)
