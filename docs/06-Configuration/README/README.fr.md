[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 06 · Configuration

Pas à pas, d'un PC vide à votre première panne d'entraînement.

## Étape 1 · Créer la VM

VMware Workstation → **Create a New Virtual Machine**

| Élément | Valeur |
|---|---|
| Installateur | ISO Debian 13 netinst (amd64) |
| CPU | 4 ou plus |
| Mémoire | 8 Go ou plus (16 Go recommandés) |
| Disque | 60 Go ou plus |
| Réseau | NAT |

Ouvrez ensuite **VM Settings → Processors** et activez **Virtualize Intel VT-x/EPT or AMD-V/RVI**. Ce n'est pas encore nécessaire, mais les futurs nœuds Windows Server s'en serviront.

**Voici ce que vous devez voir :**

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

## Étape 2 · Installer Debian 13

- **Laissez le mot de passe root vide.** Le premier utilisateur reçoit alors `sudo` automatiquement.
  (Si vous avez défini un mot de passe root, ce n'est pas grave : les scripts du laboratoire fonctionnent aussi en `root`.)
- La petite image **netinst** est recommandée. Si vous installez depuis une image DVD/BD, une source de paquets `cdrom:` reste en place ; `setup-host.sh` la désactive pour vous.
- Dans *Software selection*, choisissez **SSH server** et **standard system utilities**. Un bureau est facultatif.

Après l'installation, connectez-vous et vérifiez :

```bash
grep -E 'PRETTY_NAME|VERSION_CODENAME' /etc/os-release   # Debian 13 / trixie
sudo whoami                                             # root
ip -br a                                                # l'adresse IP de la VM
```

**Voici ce que vous devez voir :**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

## Étape 3 · Récupérer OUTAGE-Bench

```bash
sudo apt-get install -y git
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
```

> Astuce : vous pouvez travailler depuis votre PC en SSH : `ssh <utilisateur>@<IP-de-la-VM>`

**Voici ce que vous devez voir :**

![git clone](../../assets/screenshots/m1-00-03-git-clone.png)

## Étape 4 · Installer Docker et containerlab

```bash
bash lab/01-host-setup/setup-host.sh
```

| Ordre | Ce que fait le script |
|---|---|
| 1 | installe les outils de base (curl, jq, git, tcpdump, dig …) |
| 2 | installe **Docker Engine** depuis le dépôt officiel Docker (signé) |
| 3 | ajoute votre utilisateur au groupe `docker` |
| 4 | installe **containerlab** depuis le dépôt apt officiel de containerlab |
| 5 | télécharge l'image du routeur FRR |
| 6 | affiche un résumé des versions |

> Le dépôt containerlab est ajouté avec `[trusted=yes]`, comme l'indique le guide d'installation officiel de containerlab. Cela signifie que la signature du dépôt n'est pas vérifiée. Le dépôt Docker, lui, est vérifié avec sa clé de signature.

**Déconnectez-vous puis reconnectez-vous**, puis vérifiez :

```bash
docker run --rm hello-world   # fonctionne sans sudo
containerlab version
```

**Voici ce que vous devez voir :**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

## Étape 5 · Test de fumée (deux routeurs, OSPF)

```
   [ r1 ]  lo 1.1.1.1                    [ r2 ]  lo 2.2.2.2
      eth1 10.0.12.1/30 ─────────────── eth1 10.0.12.2/30
                      OSPF area 0
```

```bash
bash lab/02-smoke-test/deploy.sh
bash lab/02-smoke-test/verify.sh
```

| # | Vérification |
|---|---|
| 1 | les deux conteneurs tournent |
| 2 | l'état du voisin OSPF est **Full** |
| 3 | chaque routeur a appris la loopback de l'autre via OSPF |
| 4 | le ping 1.1.1.1 → 2.2.2.2 fonctionne |

Résultat attendu : **PASS 6 / FAIL 0**. Cette vérification est une version miniature du correcteur d'OUTAGE-Bench.

Regarder à l'intérieur d'un routeur :

```bash
sudo docker exec -it clab-outage-smoke-r1 vtysh
show ip ospf neighbor
show ip route
```

**Voici ce que vous devez voir :**

![smoke test deploy](../../assets/screenshots/m1-00-05-deploy.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

## Étape 6 · Votre première panne

```bash
bash lab/03-first-outage/break.sh   # un ticket arrive
# trouvez la cause et réparez
bash lab/03-first-outage/check.sh   # rétabli ? en combien de temps ?
```

Indices : `lab/03-first-outage/hints.md` · Réponse (après le rétablissement) : `lab/03-first-outage/answer.md`

Repartir d'un état propre : `bash lab/02-smoke-test/deploy.sh` (il redéploie avec `--reconfigure`).

## Étape 7 · Nettoyer

```bash
bash lab/02-smoke-test/destroy.sh
```

**Voici ce que vous devez voir :**

![smoke test destroyed](../../assets/screenshots/m1-00-07-destroy.png)

## Étape 8 · Votre première entreprise : Garage Labs

```
[pc1] 10.0.1.10 ── [gw] ── [sw] ──┬── [web] 10.0.2.10  nginx
 LAN du bureau     routeur switch ├── [dns] 10.0.2.53  BIND9 (garage.lan)
                                  └── [db]  10.0.2.20  PostgreSQL
```

```bash
./outage lab up garage-labs           # la première fois : télécharge 4 images (quelques minutes)
```

Attendu : `Health: 4/4`.

Jouez un scénario. Lancez les commandes **une à la fois** et attendez la fin de chacune :

```bash
./outage play garage-labs --level easy
./outage check                         # affiche les vérifications rouges
./outage shell pc1                     # enquêtez, puis corrigez
./outage hint                          # seulement si vous bloquez (−150)
./outage check                         # RECOVERED! → score et rang
./outage report                        # postmortem : cause, correction, prévention
./outage lab down
```

Un problème ? → [08 Dépannage](../../../docs/08-Troubleshooting/README/README.fr.md)

**Voici ce que vous devez voir :**

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

## Étape 9 · Toutes les entreprises, et rester à jour

Construisez chaque entreprise une fois pour vérifier qu'elle démarre en bonne santé. Une seule à la fois suffit : `./outage lab down <entreprise>` libère la mémoire.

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

Plus tard, `git pull` apporte les nouvelles entreprises et corrections :

```bash
git pull
```

![git pull](../../assets/screenshots/m1-01-02-pull-31-files.png)

![git pull, new scenarios](../../assets/screenshots/m1-02-01-pull-harder-scenarios.png)

Vérifiez de temps en temps l'espace disque : images et labos prennent de la place :

```bash
df -h /
```

![df -h](../../assets/screenshots/m1-00-08-disk.png)
