[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 09 · 레퍼런스

> 시나리오 파일은 TOML이고, 장애 하나에 파일 하나예요. 위치는 `data/scenarios/<회사>/<id>.toml`. `examples/custom-scenario/x1.toml`에서 시작하세요.

## 시나리오 파일

```toml
id = "e1"                      # = file name; neutral ids (e1, n1, h1)
company = "garage-labs"
difficulty = "easy"            # easy | normal | hard
ticket = "Our website is down and customers are calling."
hints = ["vague ...", "closer ...", "precise ..."]
rootcause = "..."              # shown in the postmortem
fix = "..."
prevention = "..."
risky_actions = ["rm -rf", "reboot"]
break_wait = 2                 # optional
grace = 300                    # optional

[[check]]                      # optional, extra
name = "the home page shows the real site"
node = "pc1"
run = "curl -s --max-time 5 http://web.$domain/"
contains = "Everything is fine."

[[inject]]                     # hidden
node = "web"
type = "exec"                  # exec | ns
run = "nginx -s stop"
```

| 필드 | 필수 | 뜻 |
|---|---|---|
| `id` | ✅ | 파일 이름과 같아야 해요. 목록에서 원인이 드러나지 않게 중립적인 이름 |
| `company` | ✅ | `companies/` 안의 폴더 이름 |
| `difficulty` | ✅ | `easy` · `normal` · `hard` |
| `ticket` | ✅ | 사용자가 하는 말. 원인이나 도구 이름은 넣지 않아요 |
| `hints` | ✅ | 막연한 것부터 정확한 것까지 3개 이상 (하나에 −150점) |
| `rootcause` · `fix` · `prevention` | ✅ | 포스트모템 내용 |
| `risky_actions` | | 플레이어가 실행하면 하나에 100점 깎이는 문자열 |
| `break_wait` | | 장애 주입 뒤 기다리는 초 (기본 2) |
| `grace` | | 감점 없는 시간(초) (기본: easy 300, normal 600, hard 900) |
| `[[check]]` | | 회사 헬스 체크 외의 추가 체크. `expect` = 출력이 정확히 일치, `contains` = 포함, 둘 다 없으면 종료 코드 0 |
| `[[inject]]` | ✅ | 회사를 망가뜨리는 명령. `exec`는 컨테이너 안에서, `ns`는 호스트에서 노드의 네트워크 네임스페이스로 실행 |

**TOML 함정:** 최상위 키는 모두 첫 `[[check]]`나 `[[inject]]`보다 **앞에** 써야 해요. 뒤에 쓰면 그 테이블 안으로 들어가 버려요.

### 변수와 시드

텍스트나 명령 안의 `$이름`은 회사 값으로 채워져요: `$web_ip`, `$db_ip`, `$dns_ip`, `$gw_server`, `$server_net`, `$office_net`, `$domain` … 게임마다 시드가 다른 IP 대역과 도메인을 고르니까 **고정 주소는 절대 쓰지 마세요.** `$` 자체를 쓰려면 `$$`. 명령 안의 셸 변수(`$i` 등)는 그대로 남아요.

```bash
./outage play garage-labs --scenario e1 --seed 42   # 같은 시드면 같은 게임
```

### 시나리오 검사

```bash
python3 tools/check_scenarios.py data/scenarios/garage-labs/e3.toml
```

빠진 필드, 테이블에 삼켜진 키, 모르는 `$변수`, 없는 노드, 원인을 말해 버리는 티켓을 잡아내요. CI가 push할 때마다 실행해요.

### 난이도 규칙

1. 명령 한 줄로는 절대 안 끝나요.
2. 증상과 원인은 다른 곳에 있어요.
3. 장애가 겹쳐 있어요. 하나를 고치면 다음 것이 드러나요.
4. 티켓에 문제가 아닌 내용이 섞여 있을 수 있어요.
5. 숨은 체크가 꼼수(가짜 페이지, 우회로)를 막아요.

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
| `outage` · `engine/` | `outage` 명령과 엔진 (파이썬 표준 라이브러리만) |
| `companies/` | 가상 회사: 토폴로지, 설정 템플릿, 헬스 체크 |
| `data/scenarios/` | 시나리오 (하나에 TOML 파일 하나) |
| `examples/custom-scenario/` | 복사해서 쓰는 설명 달린 시나리오 |
| `tests/` | 엔진 테스트 (Docker 없이 실행) |
| `tools/` | 레포 검사 (개인정보, 문서, 시나리오) |
| `CHANGELOG/` | 변경 기록 (6개국어) |
| `.github/` | 이슈 양식, 이슈 가이드, 워크플로 |
