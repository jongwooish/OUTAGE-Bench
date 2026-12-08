[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 05 · 구조

> 🚧 v0.1을 위한 설계안이에요. *now*로 표시된 부분은 이미 있어요.

```
outage (CLI / 웹 화면)
 ├─ lobby      판마다 전용 랩 생성
 ├─ lab        containerlab 토폴로지 배포·리셋·삭제                (now: lab/)
 ├─ engine     시나리오 → 시드 → 장애 주입 → 타이머 → 판정 (Python 표준 라이브러리만)
 ├─ checker    docker exec로 상태를 모아 비교                       (now: verify.sh)
 ├─ recorder   모든 명령 기록, 사용자 이름·경로·실제 IP 제거
 ├─ reporter   포스트모템 작성
 └─ web        모델 선택, 키, 실행, 비교, 제출, 리플레이 뷰어
bench/
 ├─ mcp-server AI가 쓸 수 있는 도구 4개뿐:
 │             run_command, read_ticket, read_alerts, submit_report
 ├─ providers  OpenAI 호환 / Anthropic / Gemini, 모델 목록, 로컬 AI 자동 찾기
 ├─ runner     모델(최대 10) × 시나리오 20 × 시드
 ├─ roster     추천 Top 10
 ├─ watch      새 모델·새 버전 감지
 └─ results    결과 JSON (절대 삭제하지 않음)
```

## 설계 원칙

- **정답은 서버에만.** 고장 내용, 원인, 시드는 사람에게도 AI에게도 보여 주지 않아요.
- **판마다 전용 랩.** 한 판이 다른 판에 영향을 주지 않아요.
- **언제든 리셋 가능.** 어떤 실수도 랩을 리셋하면 되돌릴 수 있어요.
- **엔진은 Python 표준 라이브러리만.** AI 부분(`bench/`)은 추가 라이브러리를 써요.

## 에디션 (예정)

| 에디션 | 내용 |
|---|---|
| 랩 | 리눅스 VM + 설치 스크립트 (플레이와 벤치마크) |
| OVA | VMware에 가져오기만 하면 되는 완성 VM |
| 웹 | 브라우저에서 보는 리더보드와 리플레이 뷰어 (구경용) |
