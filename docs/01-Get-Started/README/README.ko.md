[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 01 · 시작하기

> 🚧 OUTAGE-Bench는 v0.1을 준비하고 있어요. 이 페이지는 지금 할 수 있는 것을 설명해요.

## 필요한 것

| 항목 | 최소 | 권장 |
|---|---|---|
| 가상화 | VMware Workstation | VMware Workstation |
| 게스트 OS | Debian 13 (amd64) | Debian 13 (amd64) |
| CPU | 4 vCPU | 6–8 vCPU |
| 메모리 | 8 GB | 16 GB |
| 디스크 | 60 GB | 100 GB |
| 네트워크 | 인터넷이 되는 NAT | 인터넷이 되는 NAT |

> 테스트 결과: 스모크 테스트는 2 vCPU, 2 GB RAM VM(Debian 13.2, Docker 29.10, containerlab 0.83)에서도 돌아갔어요. 전체 회사를 띄우려면 위의 최소 사양이 필요해요.

## 지금 되는 것

1. **호스트 설정** — Debian 13에 Docker Engine과 containerlab 설치
2. **스모크 테스트** — OSPF로 연결되는 가상 라우터 2대와 자동 검사
3. **첫 장애** — 민원, 힌트, 정답이 있는 작은 연습 장애

## 다음

- VMware나 Debian이 처음이라면 여기서 천천히 시작하세요: [10 · 처음부터 차근차근](../../../docs/10-Step-by-Step/README/README.ko.md)
- 단계별 안내: [06 Configuration](../../../docs/06-Configuration/README/README.ko.md)
- 프로젝트의 개념: [04 개념](../../../docs/04-Concepts/README/README.ko.md)
