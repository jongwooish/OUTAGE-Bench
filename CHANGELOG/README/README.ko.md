[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 변경 기록

중요한 변경 사항을 여기에 기록해요. 버전은 GitHub Release로 공개돼요.

## [미출시]

### 추가
- 레포 뼈대: README, 6개국어 문서, 이슈 양식, 이슈 가이드
- `lab/01-host-setup`: Debian 13 호스트 설정 (Docker Engine, containerlab, FRR 이미지)
- `lab/02-smoke-test`: OSPF로 연결된 FRR 라우터 2대와 자동 검사(`verify.sh`)
- `lab/03-first-outage`: 민원, 힌트, 정답이 있는 첫 연습 장애
- CI: 개인정보 검사(비밀 정보, 토큰, PC 고유 경로), shellcheck, YAML, 문서 규칙
- `outage` 명령과 엔진: 가상 회사 구축, 장애 주입, 검사, 힌트, 점수, 포스트모템.
- Garage Labs (라우터, 스위치, 웹, DNS, DB, 사무실 PC)와 어려운 시나리오 5개 (easy 2, normal 2, hard 1).
- 시드로 바뀌는 IP 대역과 도메인, 난이도별 감점 없는 시간, 숨은 시나리오 체크.
- 명령 기록기(`outage shell`, `outage run`)와 위험한 명령 −100점.
- `tools/check_scenarios.py`와 `examples/custom-scenario`.
- AI 벤치: 도구 4개, 에이전트 루프, OpenAI 호환 / Anthropic / Gemini 연결, 모델 마법사, 로컬 AI 감지, `bench --pick`(최대 10개), 결과 JSON, MCP 서버.
- 리더보드: 하나로 통일한 결과 형식, `outage submit`, 제출 봇(이슈 → 검사된 PR), 6개국어 GitHub Pages 리더보드와 리플레이, `outage web`.
- 문서: `10 · 처음부터 차근차근` — VMware로 빈 PC에서 리더보드까지 천천히; README 재구성 (목차, 핵심 구성 요소, 프로젝트 구조, 기여하기, 인용)
- Nightshift Corp.: VLAN을 쓰는 본사와 전용선으로 연결된 지점 (OSPF, ISP 업링크), 노드 8개, 시나리오 5개. 참가자와 에이전트용 노드 설명 (`nodes.toml`)
