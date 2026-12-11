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

그래도 막히면 🐞 Bug report를 올려 주세요: [이슈 가이드](../../../.github/issue-guide/README/README.ko.md)
