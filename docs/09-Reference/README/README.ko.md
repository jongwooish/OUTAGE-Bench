[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 09 · 레퍼런스

> 🚧 초안이에요. 필드 이름은 v0.1 개발 중에 확정돼요.

## 시나리오 파일 (초안)

YAML 파일 하나가 장애 하나를 나타내요.

```yaml
id: garage-labs/dns-typo
difficulty: easy
requires: [dns]
ticket: "사내 주소로 접속이 안 돼요."
inject:         # 엔진이 몰래 실행
  - node: dns
    run: "<존 파일에 오타 삽입> && rndc reload"
randomize: [hostname, typo_position]
check:          # 채점관 검사
  - node: pc1
    run: "dig +short web.garage.lan"
    expect: "{{ web_ip }}"
risky_actions:  # 감점
  - "systemctl stop named"
hints:
  - "이름 풀이가 되는지부터 확인해 보세요."
  - "존 파일 문법을 검사해 보세요."
  - "named-checkzone 결과의 줄 번호를 보세요."
rootcause: "존 파일 오타로 존이 로드되지 않음 (SERVFAIL)"
postmortem:
  prevention: "존 변경을 배포하기 전에 named-checkzone 자동 실행"
```

## 버전 정책

| 버전 | 언제 | 누가 |
|---|---|---|
| `v0.1` | 모든 기능을 담은 첫 릴리스 | 관리자 |
| `v0.1.x` | 작은 수정 | 관리자 |
| `v0.2+` | Top 10의 모델 변경 | **자동** (승인 후) |
| `v0.2+` | 큰 변경 (기능, 회사, 시즌) | 관리자 |

버전별 폴더는 없어요. 각 버전은 태그와 GitHub Release예요.

## 레포 구성

| 경로 | 내용 |
|---|---|
| `lab/` | 호스트 설정과 랩 스크립트 |
| `docs/` | 문서 (6개국어) |
| `tools/` | 레포 검사 (개인정보, 문서) |
| `CHANGELOG/` | 변경 기록 (6개국어) |
| `.github/` | 이슈 양식, 이슈 가이드, 워크플로 |
