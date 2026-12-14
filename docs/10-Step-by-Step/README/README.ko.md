[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 10 · 처음부터 차근차근: 빈 PC에서 리더보드까지

이 가이드는 천천히 가요. VMware나 Debian을 한 번도 써 본 적 없다고 생각하고 썼어요.
파트를 순서대로 따라 하세요. 파트마다 마지막에 **✅ 확인**이 있어요. 확인이 통과하기 전에는 다음으로 넘어가지 마세요.

| 파트 | 할 일 | 시간 |
|---|---|---|
| [1](#파트-1--준비물) | 내 PC 확인하기 | 5분 |
| [2](#파트-2--vmware-workstation-설치) | VMware Workstation 설치 | 10분 |
| [3](#파트-3--가상-머신-만들기) | 가상 머신 만들기 | 10분 |
| [4](#파트-4--debian-13-설치) | Debian 13 설치 | 20분 |
| [5](#파트-5--내-pc에서-ssh로-접속) | 내 PC에서 SSH로 접속 | 5분 |
| [6](#파트-6--outage-bench-설치) | OUTAGE-Bench 설치 | 15분 |
| [7](#파트-7--첫-장애-풀어-보기) | 첫 장애 풀어 보기 | 15분 |
| [8](#파트-8--웹-화면) | 내 PC 브라우저로 웹 화면 쓰기 | 5분 |
| [9](#파트-9--무료-로컬-ai에게-풀게-하기) | 무료 로컬 AI에게 풀게 하기 | 20분 |
| [10](#파트-10--결과를-리더보드에-보내기) | 결과를 리더보드에 보내기 | 5분 |
| [11](#파트-11--끄기-저장하기-다시-시작하기) | 끄기, 저장하기, 다시 시작하기 | 2분 |

> **가장 중요한 규칙:** 명령은 **한 줄씩** 붙여 넣고 실행하세요. 그리고 하나가 끝날 때까지(프롬프트 `$`나 `#`가 다시 보일 때까지) 기다리세요. 여러 줄을 한꺼번에 붙여 넣으면 줄이 사라질 수 있어요.

---

## 파트 1 · 준비물

**어떻게 동작하나요?** OUTAGE-Bench는 컨테이너로 작은 *가상 회사*(라우터, 스위치, 웹 서버, DNS, 데이터베이스)를 만들고, 일부러 무언가를 고장 낸 다음, 여러분이나 AI에게 고치게 해요. 이 모든 게 PC 안의 **리눅스 가상 머신(VM) 하나** 안에서 돌아가요. 그래서 실제 PC는 건드리지 않아요.

```
 내 PC (Windows)
 └── VMware Workstation
     └── VM: Debian 13           ← 모든 일은 여기서 일어나요
         ├── Docker + containerlab
         └── 가상 회사: pc1 · gw · sw · web · dns · db
```

| 항목 | 최소 | 권장 |
|---|---|---|
| PC 메모리(RAM) | 16 GB | 32 GB |
| 남은 디스크 | 80 GB | 150 GB |
| CPU | 가상화 지원 4코어 (Intel VT-x / AMD-V) | 8코어 |
| 인터넷 | 설치하는 동안 필요 | |

**가상화가 켜져 있나요?** Windows에서 **작업 관리자 → 성능 → CPU**를 열고 **가상화: 사용**인지 보세요. *사용 안 함*이면 PC의 BIOS/UEFI 설정에서 *Intel VT-x* 또는 *SVM (AMD-V)*를 켜세요.

✅ **확인:** 작업 관리자에 *가상화: 사용*이 보여요.

---

## 파트 2 · VMware Workstation 설치

1. Broadcom 웹사이트에서 Windows용 **VMware Workstation Pro**를 내려받아요. 개인 용도는 무료이고, 내려받으려면 무료 Broadcom 계정이 필요해요.
2. 설치 프로그램을 실행하고 기본 옵션 그대로 설치해요. 재시작하라고 하면 재시작해요.
3. 기다리는 동안 Debian 설치 파일도 받아요. **https://www.debian.org/download** 에서 **amd64용 netinst ISO**(`debian-13.x.x-amd64-netinst.iso`, 약 700 MB)를 받으세요.

✅ **확인:** VMware Workstation이 열리고, *다운로드* 폴더에 `.iso` 파일이 있어요.

---

## 파트 3 · 가상 머신 만들기

VMware Workstation에서 **File → New Virtual Machine…**을 누르고 마법사에 이렇게 답해요.

| 마법사 화면 | 선택 |
|---|---|
| Type of configuration | **Typical** |
| Install from | **Installer disc image file (iso)** → *Browse…* → Debian `.iso` 파일 |
| Guest operating system | **Linux**, 버전 **Debian 12.x 64-bit** (또는 목록에서 가장 최신 *Debian* — 이건 이름표일 뿐이에요) |
| Virtual machine name | `OUTAGE-Bench` |
| Disk size | **80 GB**, *Store virtual disk as a single file* |

마지막 화면에서 *Finish*를 누르기 전에 **Customize Hardware…**를 눌러요.

| 하드웨어 | 설정 |
|---|---|
| Memory | **8192 MB**(8 GB). 파트 9(로컬 AI)를 할 거면 **12–16 GB** |
| Processors | 합계 **4**코어 (예: 프로세서 1 × 코어 4) |
| Processors → *Virtualize Intel VT-x/EPT or AMD-V/RVI* | ✔ 켜기 (지금은 안 쓰지만 나중을 위해) |
| Network Adapter | **NAT** |
| Sound card, Printer | 지워도 돼요 |

**Close → Finish**를 눌러요. VMware가 *Easy Install*을 권해도 Debian에는 쓰이지 않아요. 괜찮아요.

**이렇게 보이면 돼요:** 예시 VM: 메모리 8 GB, 프로세서 4, NAT. 이 테스트 VM의 디스크는 20 GB예요. 80 GB면 모든 회사를 돌릴 여유가 있어요.

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

✅ **확인:** 왼쪽 라이브러리에 `OUTAGE-Bench` VM이 메모리 8 GB, 프로세서 4, 디스크 80 GB, NAT로 보여요.

---

## 파트 4 · Debian 13 설치

**Power on this virtual machine**을 눌러요. VM 창 안을 클릭하면 VM에 입력할 수 있고, **Ctrl + Alt**를 누르면 마우스가 돌아와요.

설치 화면은 이렇게 진행해요. (방향키로 이동, **Space**로 체크, **Enter**로 다음)

| 설치 화면 | 답 |
|---|---|
| 부팅 메뉴 | **Graphical install** |
| 언어 / 지역 / 키보드 | 원하는 대로 |
| Hostname | `outage` (아무 이름이나 돼요) |
| Domain name | **비워 둬요** |
| Root password | **비워 둬요** → 내 사용자에 `sudo`가 자동으로 생겨요 |
| Full name / Username | 예: `player` — 기억해 두세요 |
| Password | 하나 정하고 기억해 두세요 |
| Partitioning | **Guided – use entire disk** → 하나뿐인 디스크 → **All files in one partition** → **Finish partitioning** → **Yes** |
| 패키지 관리자 | 내 나라의 미러 → `deb.debian.org`면 돼요 → 프록시는 **비워 둬요** |
| Popularity contest | **No** |
| Software selection | ☐ *Debian desktop environment* (체크 해제, 필요 없어요) · ☑ **SSH server** · ☑ **standard system utilities** |
| GRUB 설치 | **Yes** → `/dev/sda` |
| Installation complete | **Continue** — VM이 다시 시작돼요 |

다시 시작하면 글자로 된 로그인 화면이 나와요. 사용자 이름과 비밀번호를 입력해요. (비밀번호는 입력해도 화면에 안 보여요. 정상이에요.)

VM의 IP 주소를 확인하고 적어 두세요.

```bash
ip -br a
```

`lo`가 아닌 줄을 보세요. 예를 들어 `ens33  UP  192.168.126.135/24`. `/24` 앞부분이 IP예요. (여기서는 `192.168.126.135`)

**이렇게 보이면 돼요:**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

✅ **확인:** `sudo whoami`가 `root`를 출력하고, VM IP를 적어 뒀어요.

---

## 파트 5 · 내 PC에서 SSH로 접속

VMware 창에서 입력해도 되지만, 내 PC의 터미널에서 하면 복사·붙여넣기가 훨씬 쉬워요.

1. Windows에서 **터미널**(또는 PowerShell)을 열어요.
2. 접속해요. (파트 4의 사용자 이름과 IP를 넣으세요)

```bash
ssh player@192.168.126.135
```

3. 처음에는 `Are you sure you want to continue connecting?`이라고 물어요 → `yes`를 입력하고, 비밀번호를 입력해요.

이제부터 **이 가이드의 모든 명령은 이 SSH 창에서**, 즉 VM 안에서 실행해요.

> 💡 **지금 스냅샷을 찍어 두세요.** VMware에서 **VM → Snapshot → Take Snapshot…**, 이름은 `clean Debian`. 나중에 뭔가 크게 잘못돼도 몇 초 만에 이 시점으로 돌아올 수 있어요.

✅ **확인:** 터미널 프롬프트가 `player@outage:~$`처럼 보여요.

---

## 파트 6 · OUTAGE-Bench 설치

**6-1 · 프로젝트 내려받기**

```bash
sudo apt-get install -y git
```

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
```

```bash
cd OUTAGE-Bench
```

**6-2 · Docker와 containerlab 설치** (스크립트 하나가 다 해 줘요. 몇 분 걸려요)

```bash
bash lab/01-host-setup/setup-host.sh
```

기본 도구, Docker Engine(서명된 Docker 공식 저장소에서), containerlab을 설치하고, 내 사용자를 `docker` 그룹에 넣고, 마지막에 버전 요약을 보여 줘요.

**6-3 · 로그아웃했다가 다시 로그인** — 새 `docker` 그룹이 적용되려면 꼭 필요해요.

```bash
exit
```

```bash
ssh player@192.168.126.135
```

```bash
cd OUTAGE-Bench
```

**6-4 · 가상 라우터 2대로 랩 시험하기**

```bash
docker run --rm hello-world
```

```bash
bash lab/02-smoke-test/deploy.sh
```

```bash
bash lab/02-smoke-test/verify.sh
```

```bash
bash lab/02-smoke-test/destroy.sh
```

**6-5 · 첫 가상 회사 Garage Labs 만들기** (처음에는 이미지 4개를 내려받아서 몇 분 걸려요)

```bash
./outage lab up garage-labs
```

```
[pc1] ── [gw] ── [sw] ──┬── [web]  nginx
 사무실   라우터  스위치  ├── [dns]  BIND9
                         └── [db]   PostgreSQL
```

**이렇게 보이면 돼요:**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

✅ **확인:** `hello-world`가 *Hello from Docker!*를 출력하고, `verify.sh`가 **PASS 6 / FAIL 0**, `lab up`이 **Health: 4/4**로 끝나요.

> 💡 스냅샷을 하나 더 찍으세요: `OUTAGE-Bench installed`.

---

## 파트 7 · 첫 장애 풀어 보기

**7-1 · 게임 시작.** 회사를 초기화하고, 무언가를 고장 내고, 민원(티켓)을 보여 줘요. **시계는 지금부터 흘러요.**

```bash
./outage play garage-labs --level easy
```

티켓을 꼼꼼히 읽으세요. 사용자가 보는 증상만 적혀 있고, 원인은 절대 적혀 있지 않아요.

**7-2 · 채점관에게 무엇이 빨간불인지 물어보기.**

```bash
./outage check
```

상태 점검 목록과 실패한 항목을 보여 줘요. 전부 초록불이 되면 이긴 거예요.

**7-3 · 조사하기.** 노드에 셸을 열어요. 노드는 `pc1`, `gw`, `sw`, `web`, `dns`, `db`예요.

```bash
./outage shell pc1
```

이제 그 노드 *안*에 들어와 있어요. `ip a`, `ip route`, `ping`, `dig`, `curl` 같은 평범한 리눅스 도구로 문제를 따라가세요. `exit`를 입력하면 VM으로 돌아와요. 그다음 의심되는 노드를 열어요.

> 당직 엔지니어처럼 하세요. 사용자가 보는 곳(`pc1`)에서 시작해서 경로를 한 단계씩 따라가요. (라우터 → 스위치 → 서버) `shell`이나 `run`으로 실행한 명령은 모두 포스트모템에 기록돼요.

**7-4 · 고치기.** 원인을 찾은 노드에서 고치고, 다시 확인해요.

```bash
./outage check
```

**RECOVERED!**가 나오면 시계가 멈추고 점수와 랭크가 나와요.

**막혔나요?**

| 명령 | 하는 일 | 대가 |
|---|---|---|
| `./outage hint` | 다음 힌트 보기 | 하나에 −150점 |
| `./outage giveup` | 게임을 끝내고 원인 보기 | 랭크 F |
| `./outage status` | 현재 게임과 시간 보기 | 무료 |

**7-5 · 포스트모템 읽기** — 원인, 조치, 타임라인, 재발 방지:

```bash
./outage report
```

**점수 계산:** 1000점에서 시작해요. 쉬움은 5분이 무료(보통 10분, 어려움 15분)이고, 그 뒤로는 2초마다 1점씩 줄어요. 힌트는 150점, 위험한 명령(예: 무작정 지우기)은 100점이 깎여요. 랭크: S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D 그 아래.

다음에는 `--level normal`, `--level hard`도 해 보세요. `./outage list`로 모든 시나리오를 볼 수 있고, `--seed 42`를 주면 똑같은 게임을 다시 할 수 있어요.

**이렇게 보이면 돼요:**

![a ticket arrives](../../assets/screenshots/m1-02-02-e1-ticket.png)

<details>
<summary><b>스포일러:</b> 한 게임을 화면으로 따라가기 (Garage Labs h1)</summary>

민원(티켓)이 도착해요.

![민원(티켓)이 도착해요](../../assets/screenshots/m1-02-08-h1-ticket.png)

`./outage check`: 5개 중 3개 통과.

![/outage check`: 5개 중 3개 통과](../../assets/screenshots/m1-02-09-h1-check-3of5.png)

장애 하나를 고치면 4/5.

![장애 하나를 고치면 4/5](../../assets/screenshots/m1-02-10-h1-mtu-fixed.png)

두 번째 장애를 고쳐도 아직 4/5 — 세 번째가 있어요.

![두 번째 장애를 고쳐도 아직 4/5 — 세 번째가 있어요](../../assets/screenshots/m1-02-11-h1-dns-fixed.png)

전부 고치면 RECOVERED, 시간과 점수가 나와요.

![전부 고치면 RECOVERED, 시간과 점수가 나와요](../../assets/screenshots/m1-02-12-h1-recovered.png)

포스트모템과 `lab down`.

![포스트모템과 `lab down](../../assets/screenshots/m1-02-13-h1-report-lab-down.png)

</details>

✅ **확인:** **RECOVERED!**를 봤고(또는 포기했고), `./outage report`가 포스트모템을 보여 줘요.

---

## 파트 8 · 웹 화면

위의 모든 걸 내 PC의 브라우저에서도 할 수 있어요.

```bash
./outage web --host 0.0.0.0
```

이런 주소를 출력해요.

```
OUTAGE-Bench web is running. Open:

  http://192.168.126.135:8765/?token=K7Q2M9XW4P
```

1. `?token=…`까지 **주소 전체**를 내 PC 브라우저(Chrome, Edge …)에 붙여 넣어요.
2. 토큰은 이 화면의 비밀번호예요. 정확히 입력하세요. `web`을 켤 때마다 바뀌어요.
3. 쓰는 동안 SSH 창은 열어 두세요. 그 창에서 **Ctrl + C**를 누르면 웹 화면이 꺼져요.

웹 화면에서는 내 모델 목록을 보고, AI 실행을 시작하고, 결과를 보고, 리더보드 제출용 글을 만들 수 있어요.

**이렇게 보이면 돼요:**

![the web screen in a browser](../../assets/screenshots/m4-01-01-web-screen.png)

✅ **확인:** 내 PC 브라우저에서 OUTAGE-Bench 페이지가 열려요.

---

## 파트 9 · 무료 로컬 AI에게 풀게 하기

유료 API 키는 필요 없어요. **Ollama**가 VM 안에서 작은 모델을 무료로 돌려요. 클라우드 모델보다 느리지만 돈은 들지 않아요.

> 먼저 VM 메모리를 늘려요. VM을 끄고(`sudo poweroff`), *VM Settings*에서 **Memory를 12–16 GB**로 바꾸고, 다시 켜요.

**9-1 · Ollama 설치와 작은 모델 내려받기** (약 2.5 GB)

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

```bash
ollama pull qwen3:4b
```

**9-2 · OUTAGE-Bench가 알아보는지 확인.** 로컬 모델은 자동으로 찾아요. 키도, 마법사도 필요 없어요.

```bash
./outage model list
```

`qwen3:4b (Ollama)`가 준비됨(ready)으로 보여야 해요.

**9-3 · 시나리오 하나 풀게 하기**

```bash
./outage bench --model qwen3:4b --scenario e1 --seeds 1
```

몇 번 실행될지 보여 주고 `Start? [y/N]`라고 물어요 → `y`를 입력해요.

목록에서 고르려면 `./outage bench --pick`, 아니면 웹 화면에서 **Run**을 눌러도 돼요.

AI도 똑같은 티켓을 받고, 도구는 딱 네 개만 써요. 티켓 읽기, 알람 읽기, 노드에서 명령 하나 실행하기, 보고서 제출하기. 사람과 같은 규칙, 같은 점수로 풀어요. 한 번 실행은 도구 호출 60번이나 30분이 되면 멈춰요.

> 유료·무료 클라우드 모델(Anthropic, OpenAI, Gemini, GitHub Models, Groq, OpenRouter …)은 `./outage model add`로 추가해요. 키는 내 컴퓨터에만 남아요. [07 벤치마크](../../07-Bench/README/README.ko.md)를 보세요.

**이렇게 보이면 돼요:**

![model list with an Ollama model ready](../../assets/screenshots/m3-01-01-model-list-ollama-ready.png)

✅ **확인:** 실행이 결과 한 줄(복구 여부, 시간, 점수)로 끝나요.

---

## 파트 10 · 결과를 리더보드에 보내기

끝난 게임은 모두(내 것도, 내 모델 것도) VM에 저장돼요. **내가 고르기 전에는 아무것도 보내지 않아요.**

1. 제출용 글을 만들어요.

```bash
./outage submit
```

(`./outage submit --list`로 무엇이 보내질지 먼저 볼 수 있어요. 웹 화면에는 **Make a submission** 버튼이 있어요.)

2. 출력된 글 전체를 복사해요.
3. GitHub에서 저장소 → **Issues → New issue → 📊 Result submission**을 열고, 양식에 붙여 넣고 제출해요.
4. 봇이 모든 걸 다시 확인하고(점수, 기록된 명령, 키나 개인 정보가 없는지) 풀 리퀘스트를 열어요. 관리자가 머지하면 결과가 모든 명령의 리플레이와 함께 **[리더보드](https://jongwooish.github.io/OUTAGE-Bench/)**에 나와요.

**이렇게 보이면 돼요:**

![the bot comment and the pull request](../../assets/screenshots/m4-01-02-bot-comment-and-pr.png)

✅ **확인:** 봇이 내 이슈에 결과가 검사를 통과했다고 댓글을 달아요.

---

## 파트 11 · 끄기, 저장하기, 다시 시작하기

**오늘은 그만할 때:**

```bash
./outage lab down
```

```bash
sudo poweroff
```

**나중에 다시 할 때:** VMware에서 VM을 켜고, SSH로 접속하고(파트 5), 그다음:

```bash
cd OUTAGE-Bench
```

```bash
git pull
```

```bash
./outage lab up garage-labs
```

`git pull`로 최신 시나리오와 수정 사항을 받아요.

---

## 문제가 생기면

| 보이는 것 | 할 일 |
|---|---|
| `permission denied ... docker.sock` | 설치 후 로그아웃·로그인을 안 했어요(6-3). 지금 하세요. |
| `ssh: connect ... timed out` | VM이 꺼졌거나 IP가 바뀌었어요. VMware 창에서 `ip -br a`를 실행하세요. |
| 붙여 넣은 뒤 줄이 사라짐 | **한 줄씩** 붙여 넣으세요. |
| 내 PC에서 웹 페이지가 안 열림 | `--host 0.0.0.0`으로 켰나요? IP가 VM의 IP인가요? `?token=…` 부분까지 다 있나요? |
| `Health`가 4/4가 아님 | `./outage lab reset`을 실행하세요. |
| 디스크가 가득 참 | `df -h`로 확인하고, `docker system prune`으로 오래된 이미지를 지워요. |
| 그 밖의 문제 | 스냅샷으로 돌아가거나, [08 트러블슈팅](../../08-Troubleshooting/README/README.ko.md)을 보세요. |

더 보기: [02 사용 방법](../../02-How-to-Use/README/README.ko.md) (모든 명령) · [07 벤치마크](../../07-Bench/README/README.ko.md) (AI 모델)
