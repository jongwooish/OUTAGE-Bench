[English](../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md)

# 06 · Configuration

빈 PC에서 첫 연습 장애까지, 단계별로 따라 해요.

## 1단계 · VM 만들기

VMware Workstation → **Create a New Virtual Machine**

| 항목 | 값 |
|---|---|
| 설치 이미지 | Debian 13 netinst ISO (amd64) |
| CPU | 4개 이상 |
| 메모리 | 8 GB 이상 (16 GB 권장) |
| 디스크 | 60 GB 이상 |
| 네트워크 | NAT |

만든 뒤 **VM Settings → Processors**에서 **Virtualize Intel VT-x/EPT or AMD-V/RVI**를 켜요. 지금은 안 써도 되지만, 나중에 Windows Server 노드가 이 기능을 써요.

**이렇게 보이면 돼요:**

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

## 2단계 · Debian 13 설치

- **root 비밀번호는 비워 두세요.** 그러면 처음 만드는 사용자가 자동으로 `sudo`를 쓸 수 있어요.
  (root 비밀번호를 설정했어도 괜찮아요. 랩 스크립트는 `root`로도 실행돼요.)
- 작은 **netinst** 이미지를 권장해요. DVD/BD 이미지로 설치하면 `cdrom:` 저장소 줄이 남는데, `setup-host.sh`가 알아서 꺼 줘요.
- *Software selection*에서 **SSH server**와 **standard system utilities**를 고르세요. 데스크톱은 선택이에요.

설치가 끝나면 로그인해서 확인해요.

```bash
grep -E 'PRETTY_NAME|VERSION_CODENAME' /etc/os-release   # Debian 13 / trixie
sudo whoami                                             # root
ip -br a                                                # VM의 IP 주소
```

**이렇게 보이면 돼요:**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

## 3단계 · OUTAGE-Bench 받기

```bash
sudo apt-get install -y git
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
```

> 팁: 내 PC에서 SSH로 접속해서 작업해도 돼요: `ssh <사용자>@<VM-IP>`

**이렇게 보이면 돼요:**

![git clone](../../assets/screenshots/m1-00-03-git-clone.png)

## 4단계 · Docker와 containerlab 설치

```bash
bash lab/01-host-setup/setup-host.sh
```

| 순서 | 스크립트가 하는 일 |
|---|---|
| 1 | 기본 도구 설치 (curl, jq, git, tcpdump, dig …) |
| 2 | Docker 공식 저장소에서 **Docker Engine** 설치 (서명 검증) |
| 3 | 내 사용자를 `docker` 그룹에 추가 |
| 4 | containerlab 공식 apt 저장소에서 **containerlab** 설치 |
| 5 | FRR 라우터 이미지 받기 |
| 6 | 버전 요약 출력 |

> containerlab 저장소는 containerlab 공식 설치 안내대로 `[trusted=yes]`로 추가돼요. 저장소 서명을 검증하지 않는다는 뜻이에요. Docker 저장소는 서명 키로 검증해요.

**로그아웃했다가 다시 로그인한 뒤** 확인해요.

```bash
docker run --rm hello-world   # sudo 없이 되면 OK
containerlab version
```

**이렇게 보이면 돼요:**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

## 5단계 · 스모크 테스트 (라우터 2대, OSPF)

```
   [ r1 ]  lo 1.1.1.1                    [ r2 ]  lo 2.2.2.2
      eth1 10.0.12.1/30 ─────────────── eth1 10.0.12.2/30
                      OSPF area 0
```

```bash
bash lab/02-smoke-test/deploy.sh
bash lab/02-smoke-test/verify.sh
```

| # | 검사 |
|---|---|
| 1 | 컨테이너 2개가 실행 중인가 |
| 2 | OSPF 이웃 상태가 **Full**인가 |
| 3 | 서로의 루프백 경로를 OSPF로 배웠나 |
| 4 | ping 1.1.1.1 → 2.2.2.2 성공 |

기대 결과: **PASS 6 / FAIL 0**. 이 검사는 OUTAGE-Bench 채점관의 축소판이에요.

라우터 안에 들어가 보기:

```bash
sudo docker exec -it clab-outage-smoke-r1 vtysh
show ip ospf neighbor
show ip route
```

**이렇게 보이면 돼요:**

![smoke test deploy](../../assets/screenshots/m1-00-05-deploy.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

## 6단계 · 첫 장애

```bash
bash lab/03-first-outage/break.sh   # 민원 도착
# 원인을 찾아서 고치기
bash lab/03-first-outage/check.sh   # 복구됐나? 얼마나 걸렸나?
```

힌트: `lab/03-first-outage/hints.md` · 정답(복구한 뒤에): `lab/03-first-outage/answer.md`

깨끗한 상태로 다시 시작: `bash lab/02-smoke-test/deploy.sh` (`--reconfigure`로 다시 배포해요)

## 7단계 · 정리

```bash
bash lab/02-smoke-test/destroy.sh
```

**이렇게 보이면 돼요:**

![smoke test destroyed](../../assets/screenshots/m1-00-07-destroy.png)

## 8단계 · 첫 회사: Garage Labs

```
[pc1] 10.0.1.10 ── [gw] ── [sw] ──┬── [web] 10.0.2.10  nginx
 사무실 LAN        라우터  스위치 ├── [dns] 10.0.2.53  BIND9 (garage.lan)
                                  └── [db]  10.0.2.20  PostgreSQL
```

```bash
./outage lab up garage-labs           # 처음엔 이미지 4개를 받아서 몇 분 걸려요
```

기대 결과: `Health: 4/4`

시나리오를 하나 플레이해요. 명령은 **한 줄씩**, 앞 명령이 끝난 뒤에 실행하세요.

```bash
./outage play garage-labs --level easy
./outage check                         # 어떤 체크가 빨간지 보여 줘요
./outage shell pc1                     # 조사하고 고치기
./outage hint                          # 막혔을 때만 (−150점)
./outage check                         # RECOVERED! → 점수와 등급
./outage report                        # 포스트모템: 원인, 해결, 재발 방지
./outage lab down
```

문제가 생겼나요? → [08 트러블슈팅](../../../docs/08-Troubleshooting/README/README.ko.md)

**이렇게 보이면 돼요:**

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

## 9단계 · 모든 회사 띄워 보기, 최신 상태 유지

회사마다 한 번씩 띄워서 정상으로 올라오는지 보세요. 한 번에 하나만 돌리면 돼요. `./outage lab down <회사>`로 메모리를 비워요.

```bash
./outage lab up nightshift-corp
```

![Nightshift Corp. Health 6/6](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

```bash
./outage lab down nightshift-corp
```

```bash
./outage lab up maple-high
```

![Maple High Health 7/7](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

나중에 `git pull`을 하면 새 회사와 수정 사항을 받아요:

```bash
git pull
```

![git pull](../../assets/screenshots/m1-01-02-pull-31-files.png)

![git pull, new scenarios](../../assets/screenshots/m1-02-01-pull-harder-scenarios.png)

가끔 남은 디스크 공간을 확인하세요. 이미지와 랩이 공간을 차지해요:

```bash
df -h /
```

![df -h](../../assets/screenshots/m1-00-08-disk.png)
