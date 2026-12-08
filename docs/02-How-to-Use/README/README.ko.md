[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 02 · 사용 방법

> 🚧 *예정*으로 표시된 명령은 v0.1 개발 중에 추가돼요.

## 지금 사용 가능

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
| `outage lab up <회사>` | 가상 회사 시작 |
| `outage play <회사> --level easy` | 시나리오 플레이 |
| `outage play --random` | 랜덤 출동: 어떤 회사, 어떤 장애인지 모르고 시작 |
| `outage hint` | 다음 힌트 보기 (감점) |
| `outage check` | 채점관에게 복구 여부 확인 |
| `outage report` | 포스트모템 보기 |
| `outage model add` | 마법사로 AI 모델 추가 (코딩 없음) |
| `outage bench --pick` | 최대 10개 모델을 골라 벤치마크 실행 |
| `outage web` | 브라우저로 웹 화면 열기 |
