[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 08 · 트러블슈팅

OUTAGE-Bench를 만들면서 발견한 문제를 여기에 모아요. 프로젝트가 진행되면서 스크린샷도 추가돼요.

| 증상 | 확인할 것 |
|---|---|
| `Could not read the Docker repository` | Docker 공식 저장소가 내 아키텍처의 Debian 13(trixie)을 지원하는지. `sudo apt-get update`를 실행해서 전체 에러를 읽어 보세요. |
| `setup-host.sh`를 실행하자마자 빨간 `[x]` 줄의 글자가 `♦`로 깨짐 | 예전 패키지가 `root` 실행을 거부했고, 텍스트 콘솔은 한글을 표시하지 못해요. 현재 스크립트를 쓰세요 (`root`나 sudo 사용자로 실행되고 영어로 출력해요). |
| `E: The repository 'cdrom://[Debian GNU/Linux ...]' does not have a Release file.` | Debian을 DVD/BD 이미지로 설치해서 `/etc/apt/sources.list`에 `cdrom:` 저장소가 남아 있어요. 현재 `setup-host.sh`는 이 줄을 자동으로 끄고 공식 미러를 추가해요. 직접 고치려면 `deb cdrom:` 줄 앞에 `#`을 붙이고, 인터넷 저장소가 없으면 `deb http://deb.debian.org/debian trixie main contrib non-free non-free-firmware` 같은 한 줄 형식으로 추가한 뒤 `apt-get update`를 실행하세요. |
| `E: Malformed entry 1 in sources file /etc/apt/sources.list.d/debian.sources (URI)` | `.sources` 파일을 입력하거나 붙여 넣는 중에 오타나 줄 앞 공백이 들어갔어요. 파일을 지우고 `/etc/apt/sources.list`에 한 줄 형식(`deb http://...`)으로 넣으세요. 명령은 VMware 화면 대신 SSH로 붙여 넣는 게 좋아요. |
| containerlab 설치 중 `usermod: user '' does not exist` (`root`로 실행 시) | 무시해도 돼요. containerlab 패키지가 실행한 사용자를 `clab_admins` 그룹에 넣으려다가, `root`라서 대상 사용자가 없을 뿐이에요. `root`는 그대로 containerlab을 쓸 수 있어요. |
| `./outage: No such file or directory` | 저장소 폴더에서 실행하세요(`cd ~/OUTAGE-Bench`). `git pull`로 최신 버전을 받았는지도 확인하세요. |
| 0초 만에 `RECOVERED`가 나오거나, 고치는 명령이 check보다 먼저 실행된 것 같음 | 여러 줄을 한꺼번에 붙여 넣었어요. 명령은 한 줄씩, 앞 명령이 끝난 뒤에 실행하세요. |
| nginx를 켤 때 `bind() to 0.0.0.0:80 failed (98: Address in use)` | nginx가 이미 실행 중이에요. 다시 켜기 전에 `ps`로 확인하세요. |
| `The lab was rebuilt during the game … does not count` | 게임 중에 `lab up`이나 `lab reset`을 실행해서 장애가 초기화됐어요. 시나리오를 다시 시작하세요. |
| `./outage lab up`이 `Health: 3/4` 이하로 끝남 | 1분 기다린 뒤 `./outage check`를 실행하세요. 계속 빨간색이면 `./outage lab reset`. |
| `permission denied ... docker.sock` | `setup-host.sh` 후 다시 로그인하지 않았어요. 로그아웃 후 재로그인하거나 재부팅하세요. |
| FRR 이미지를 받지 못함 | VM에 인터넷(NAT)이 필요해요. `ping -c 3 1.1.1.1`을 해 보고, `docker pull quay.io/frrouting/frr:10.4.1`로 에러를 확인하세요. |
| `containerlab: command not found` | `lab/01-host-setup/setup-host.sh`를 다시 실행하고 요약을 확인하세요. |
| OSPF가 Full이 안 됨 | 1분 정도 기다린 뒤 `sudo docker logs clab-outage-smoke-r1`을 확인하세요. |
| 배포 직후 `verify.sh`가 FAIL | OSPF는 10–40초가 걸려요. `verify.sh`를 다시 실행하세요. |

## 실제로 겪은 문제 화면

### `./outage: No such file or directory`

새 버전이 아직 GitHub에 올라가지 않아서 `git pull`이 *Already up to date*라고 했어요. 올라간 뒤 다시 pull 하면 돼요.

![./outage: No such file or directory](../../assets/screenshots/m1-01-01-pull-not-pushed.png)

### 0초 만에 `RECOVERED`

여러 줄을 한꺼번에 붙여 넣어서 첫 확인보다 수정이 먼저 실행됐어요. 한 줄씩 실행하세요.

![0초 만에 `RECOVERED](../../assets/screenshots/m1-02-07-recovered-0s-error.png)

### `bind() ... failed (98: Address in use)`

nginx가 이미 실행 중인데 한 번 더 시작했어요.

![bind() ... failed (98: Address in use)](../../assets/screenshots/m1-02-03-nginx-address-in-use.png)

## 시나리오를 만들면서 겪은 문제

> ⚠️ 아래 사례에는 Garage Labs 시나리오의 정답이 나와요. 직접 풀어 본 뒤에, 또는 내 시나리오에서 같은 문제를 만났을 때 열어 보세요.

<details>
<summary><b>스포일러:</b> 맞는 해결책이 안 먹힘: containerlab 기본 MTU는 9500 (Garage Labs h1)</summary>

정답(`ip link set eth2 mtu 1500`)을 넣었는데도 4/5에서 멈췄어요. containerlab은 따로 정하지 않으면 링크 MTU를 **9500**으로 만들어서, 9500 포트들 사이에 1500 포트 하나가 끼어 큰 프레임이 계속 버려졌어요.

![stuck at 4/5](../../assets/screenshots/m1-02-05-h1-not-recovered-error.png)

![eth1/3/4 MTU 9500](../../assets/screenshots/m1-02-06-h1-mtu-9500-cause.png)

이제 모든 토폴로지의 모든 링크에 `mtu: 1500`을 적어요. 직접 회사를 만들 때도 똑같이 하세요.

</details>

<details>
<summary><b>스포일러:</b> 너무 일찍 복구됨: 관리망으로 랩을 우회한 경로 (Garage Labs n2)</summary>

진짜로 고치기도 전에 RECOVERED가 나왔어요. 컨테이너에는 containerlab이 만든 관리용 인터페이스(eth0)가 있었고, 트래픽이 고장 난 경로 대신 그쪽으로 돌아갔어요.

![3/4 before the fix](../../assets/screenshots/m2-01-04-n2-check-3of4-error.png)

![recovered too early](../../assets/screenshots/m2-01-05-n2-recovered-too-early-error.png)

![traffic left through eth0](../../assets/screenshots/m2-01-06-n2-curl-via-mgmt-cause.png)

![isolated lab, 4/4](../../assets/screenshots/m2-01-08-lab-up-isolated-4of4.png)

그 뒤 진짜 해결 과정:

![n2-check-2of4](../../assets/screenshots/m2-01-09-n2-check-2of4.png)

![n2-arp-permanent](../../assets/screenshots/m2-01-07-n2-arp-permanent.png)

![n2-arp-fixed-3of4](../../assets/screenshots/m2-01-10-n2-arp-fixed-3of4.png)

![n2-recovered](../../assets/screenshots/m2-01-11-n2-recovered.png)

이제 랩을 만든 뒤 모든 노드의 eth0을 꺼서, 노드끼리는 회사 네트워크로만 통신해요. 마지막 사진은 격리된 뒤에도 랩이 정상인 모습이에요.

</details>

<details>
<summary><b>스포일러:</b> 파일을 고쳤는데 검사가 계속 빨간색 (Garage Labs e2)</summary>

설정 파일은 고쳤는데 아무것도 바뀌지 않았어요. 서비스는 시작하거나 다시 읽을 때만 파일을 읽어서, 파일만 고치면 그때까지 아무 효과가 없어요.

![3/5 at the start](../../assets/screenshots/m2-01-01-e2-check-3of5.png)

![file edited, still 3/5](../../assets/screenshots/m2-01-02-e2-file-only-still-3of5.png)

![recovered after the reload](../../assets/screenshots/m2-01-03-e2-recovered.png)

Garage Labs n1에서도 같은 교훈, 그리고 기록기가 쓴 포스트모템:

![n1: rndc reload, recovered](../../assets/screenshots/m1-02-04-n1-verified.png)

![postmortem](../../assets/screenshots/m2-02-01-e2-seed7-report-recorder.png)

설정을 고친 뒤에는 서비스를 다시 읽게 하거나 재시작하고(`rndc reload`, `nginx -s reload`, `maple-dhcpd restart` …) `./outage check`를 다시 실행하세요.

</details>

<details>
<summary><b>스포일러:</b> 위 두 문제의 전체 화면</summary>

0초 복구와 nginx 에러의 전체 화면이에요. 실행한 명령까지 보여요.

![0-second recovery, full screen](../../assets/screenshots/m1-02-07-h1-zero-seconds-error.png)

![nginx Address in use, full screen](../../assets/screenshots/m1-02-03-e1-not-broken-error.png)

</details>

그래도 막히면 🐞 Bug report를 올려 주세요: [이슈 가이드](../../../.github/issue-guide/README/README.ko.md)
