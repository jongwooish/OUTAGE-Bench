[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 10 · Pas à pas : d'un PC vide au classement

Ce guide avance lentement. Il suppose que vous n'avez jamais utilisé VMware ni Debian.
Suivez les parties dans l'ordre. Chaque partie se termine par une **✅ Vérification** : ne continuez pas tant qu'elle n'est pas validée.

| Partie | Ce que vous faites | Durée |
|---|---|---|
| [1](#partie-1--ce-quil-vous-faut) | Vérifier votre PC | 5 min |
| [2](#partie-2--installer-vmware-workstation) | Installer VMware Workstation | 10 min |
| [3](#partie-3--créer-la-machine-virtuelle) | Créer la machine virtuelle | 10 min |
| [4](#partie-4--installer-debian-13) | Installer Debian 13 | 20 min |
| [5](#partie-5--se-connecter-en-ssh-depuis-votre-pc) | Se connecter en SSH depuis votre PC | 5 min |
| [6](#partie-6--installer-outage-bench) | Installer OUTAGE-Bench | 15 min |
| [7](#partie-7--résoudre-votre-première-panne) | Résoudre votre première panne | 15 min |
| [8](#partie-8--lécran-web) | Utiliser l'écran web depuis le navigateur du PC | 5 min |
| [9](#partie-9--faire-jouer-une-ia-locale-gratuite) | Faire jouer une IA locale gratuite | 20 min |
| [10](#partie-10--envoyer-vos-résultats-au-classement) | Envoyer vos résultats au classement | 5 min |
| [11](#partie-11--arrêter-sauvegarder-et-revenir) | Arrêter, sauvegarder et revenir | 2 min |

> **Règle d'or :** collez et lancez les commandes **une ligne à la fois**, et attendez la fin de chacune (l'invite `$` ou `#` réapparaît). Coller un bloc entier peut faire perdre des lignes.

---

## Partie 1 · Ce qu'il vous faut

**Comment ça marche.** OUTAGE-Bench construit une petite *entreprise virtuelle* (routeurs, commutateur, serveur web, DNS, base de données) avec des conteneurs, casse quelque chose exprès, puis vous demande — ou demande à une IA — de le réparer. Tout tourne dans **une seule machine virtuelle (VM) Linux** sur votre PC : votre vrai PC n'est pas touché.

```
 Votre PC (Windows)
 └── VMware Workstation
     └── VM : Debian 13          ← tout se passe ici
         ├── Docker + containerlab
         └── entreprise virtuelle : pc1 · gw · sw · web · dns · db
```

| Élément | Minimum | Mieux |
|---|---|---|
| Mémoire du PC (RAM) | 16 Go | 32 Go |
| Disque libre | 80 Go | 150 Go |
| Processeur | 4 cœurs avec virtualisation (Intel VT-x / AMD-V) | 8 cœurs |
| Internet | nécessaire pendant l'installation | |

**La virtualisation est-elle activée ?** Sous Windows, ouvrez **Gestionnaire des tâches → Performance → Processeur** et cherchez **Virtualisation : Activé**. Si c'est *Désactivé*, activez *Intel VT-x* ou *SVM (AMD-V)* dans le BIOS/UEFI de votre PC.

✅ **Vérification :** le Gestionnaire des tâches affiche *Virtualisation : Activé*.

---

## Partie 2 · Installer VMware Workstation

1. Téléchargez **VMware Workstation Pro** pour Windows sur le site de Broadcom. Il est gratuit pour un usage personnel ; un compte Broadcom gratuit est nécessaire pour le télécharger.
2. Lancez l'installateur et gardez les options par défaut. Redémarrez le PC s'il le demande.
3. Pendant ce temps, téléchargez l'installateur Debian : allez sur **https://www.debian.org/download** et prenez l'**ISO netinst pour amd64** (`debian-13.x.x-amd64-netinst.iso`, environ 700 Mo).

✅ **Vérification :** VMware Workstation s'ouvre et le fichier `.iso` est dans votre dossier *Téléchargements*.

---

## Partie 3 · Créer la machine virtuelle

Dans VMware Workstation, cliquez sur **File → New Virtual Machine…** et répondez à l'assistant :

| Écran de l'assistant | Choix |
|---|---|
| Type of configuration | **Typical** |
| Install from | **Installer disc image file (iso)** → *Browse…* → l'`.iso` Debian |
| Guest operating system | **Linux**, version **Debian 12.x 64-bit** (ou la *Debian* la plus récente de la liste — ce n'est qu'une étiquette) |
| Virtual machine name | `OUTAGE-Bench` |
| Disk size | **80 Go**, *Store virtual disk as a single file* |

Sur le dernier écran, cliquez sur **Customize Hardware…** avant *Finish* :

| Matériel | Valeur |
|---|---|
| Memory | **8192 Mo** (8 Go). **12–16 Go** si vous prévoyez la partie 9 (IA locale) |
| Processors | **4** cœurs au total (par ex. 1 processeur × 4 cœurs) |
| Processors → *Virtualize Intel VT-x/EPT or AMD-V/RVI* | ✔ activé (inutile aujourd'hui, prêt pour plus tard) |
| Network Adapter | **NAT** |
| Sound card, Printer | peuvent être supprimés |

Cliquez sur **Close → Finish**. Si VMware propose *Easy Install*, il n'est pas utilisé pour Debian ; ce n'est pas grave.

**Voici ce que vous devez voir :** VM d'exemple : 8 Go de mémoire, 4 processeurs, NAT. Ce VM de test a un disque de 20 Go ; 80 Go laissent de la place pour toutes les entreprises.

![VMware VM settings](../../assets/screenshots/m1-00-01-vm-resources.png)

✅ **Vérification :** la VM `OUTAGE-Bench` apparaît dans la bibliothèque à gauche avec 8 Go de mémoire, 4 processeurs, 80 Go de disque et NAT.

---

## Partie 4 · Installer Debian 13

Cliquez sur **Power on this virtual machine**. Cliquez dans la fenêtre de la VM pour y taper ; appuyez sur **Ctrl + Alt** pour récupérer la souris.

Suivez l'installateur ainsi (flèches pour se déplacer, **Espace** pour cocher, **Entrée** pour continuer) :

| Écran de l'installateur | Réponse |
|---|---|
| Menu de démarrage | **Graphical install** |
| Langue / Pays / Clavier | à votre choix |
| Hostname | `outage` (n'importe quel nom convient) |
| Domain name | laisser **vide** |
| Root password | laisser **vide** → votre utilisateur reçoit `sudo` automatiquement |
| Full name / Username | par ex. `player` — retenez-le |
| Password | choisissez-en un et retenez-le |
| Partitioning | **Guided – use entire disk** → le seul disque → **All files in one partition** → **Finish partitioning** → **Yes** |
| Gestionnaire de paquets | un miroir de votre pays → `deb.debian.org` convient → proxy **vide** |
| Popularity contest | **No** |
| Software selection | ☐ *Debian desktop environment* (décocher, inutile) · ☑ **SSH server** · ☑ **standard system utilities** |
| Installer GRUB | **Yes** → `/dev/sda` |
| Installation complete | **Continue** — la VM redémarre |

Après le redémarrage, une connexion en mode texte s'affiche. Tapez votre nom d'utilisateur et votre mot de passe (le mot de passe ne s'affiche pas pendant la saisie — c'est normal).

Trouvez l'adresse IP de la VM et notez-la :

```bash
ip -br a
```

Regardez la ligne qui n'est pas `lo`, par exemple `ens33  UP  192.168.126.135/24`. L'IP est la partie avant `/24` (ici `192.168.126.135`).

**Voici ce que vous devez voir :**

![Debian 13 login with nproc and free](../../assets/screenshots/m1-00-02-vm-specs.png)

✅ **Vérification :** `sudo whoami` affiche `root`, et vous avez noté l'IP de la VM.

---

## Partie 5 · Se connecter en SSH depuis votre PC

Taper dans la fenêtre VMware fonctionne, mais copier-coller est bien plus simple depuis le terminal de votre PC.

1. Sous Windows, ouvrez **Terminal** (ou PowerShell).
2. Connectez-vous (avec votre nom d'utilisateur et l'IP de la partie 4) :

```bash
ssh player@192.168.126.135
```

3. La première fois, la question `Are you sure you want to continue connecting?` s'affiche → tapez `yes`, puis votre mot de passe.

À partir de maintenant, **toutes les commandes de ce guide s'exécutent dans cette fenêtre SSH**, à l'intérieur de la VM.

> 💡 **Prenez un instantané maintenant.** Dans VMware : **VM → Snapshot → Take Snapshot…**, nommez-le `clean Debian`. Si quelque chose tourne mal plus tard, vous revenez à ce point en quelques secondes.

✅ **Vérification :** l'invite ressemble à `player@outage:~$`.

---

## Partie 6 · Installer OUTAGE-Bench

**6-1 · Télécharger le projet**

```bash
sudo apt-get install -y git
```

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
```

```bash
cd OUTAGE-Bench
```

**6-2 · Installer Docker et containerlab** (un seul script fait tout ; quelques minutes)

```bash
bash lab/01-host-setup/setup-host.sh
```

Il installe les outils de base, Docker Engine (depuis le dépôt signé de Docker), containerlab, vous ajoute au groupe `docker` et affiche un résumé des versions à la fin.

**6-3 · Se déconnecter puis se reconnecter** — nécessaire pour que le nouveau groupe `docker` soit pris en compte.

```bash
exit
```

```bash
ssh player@192.168.126.135
```

```bash
cd OUTAGE-Bench
```

**6-4 · Tester le labo avec deux routeurs virtuels**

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

**6-5 · Construire la première entreprise virtuelle, Garage Labs** (la première fois, 4 images sont téléchargées — quelques minutes)

```bash
./outage lab up garage-labs
```

```
[pc1] ── [gw] ── [sw] ──┬── [web]  nginx
 bureau   routeur commut. ├── [dns]  BIND9
                         └── [db]   PostgreSQL
```

**Voici ce que vous devez voir :**

![setup-host.sh summary](../../assets/screenshots/m1-00-04-setup-rerun.png)

![verify.sh PASS 6 / FAIL 0](../../assets/screenshots/m1-00-06-verify-pass.png)

![lab up garage-labs Health 4/4](../../assets/screenshots/m1-01-03-lab-up-health-4of4.png)

✅ **Vérification :** `hello-world` affiche *Hello from Docker!*, `verify.sh` affiche **PASS 6 / FAIL 0**, et `lab up` se termine par **Health: 4/4**.

> 💡 Prenez un autre instantané : `OUTAGE-Bench installed`.

---

## Partie 7 · Résoudre votre première panne

**7-1 · Lancer une partie.** Elle réinitialise l'entreprise, casse quelque chose et affiche un ticket. **Le chronomètre démarre maintenant.**

```bash
./outage play garage-labs --level easy
```

Lisez le ticket attentivement — il décrit ce que voient les utilisateurs, jamais la cause.

**7-2 · Demander au vérificateur ce qui est rouge.**

```bash
./outage check
```

Il liste les contrôles de santé et ceux qui échouent. Quand tout est vert, vous avez gagné.

**7-3 · Enquêter.** Ouvrez un shell sur un nœud. Les nœuds sont `pc1`, `gw`, `sw`, `web`, `dns` et `db`.

```bash
./outage shell pc1
```

Vous êtes maintenant *dans* ce nœud. Suivez le problème avec les outils Linux habituels, par exemple `ip a`, `ip route`, `ping`, `dig`, `curl`. Tapez `exit` pour revenir à la VM, puis ouvrez le nœud suivant que vous soupçonnez.

> Travaillez comme un ingénieur d'astreinte : partez de ce que voit l'utilisateur (`pc1`) et suivez le chemin étape par étape (routeur → commutateur → serveur). Chaque commande lancée par `shell` ou `run` est enregistrée pour le post-mortem.

**7-4 · Réparer** sur le nœud où vous avez trouvé la cause, puis vérifier à nouveau :

```bash
./outage check
```

Quand **RECOVERED!** s'affiche, le chronomètre s'arrête et vous obtenez votre score et votre rang.

**Bloqué ?**

| Commande | Ce qu'elle fait | Coût |
|---|---|---|
| `./outage hint` | affiche l'indice suivant | −150 points chacun |
| `./outage giveup` | termine la partie et montre la cause | rang F |
| `./outage status` | affiche la partie en cours et le temps | gratuit |

**7-5 · Lire le post-mortem** — cause, correction, chronologie et prévention :

```bash
./outage report
```

**Comment fonctionnent les points :** vous partez de 1000. easy vous donne 5 minutes gratuites (normal 10, hard 15) ; ensuite vous perdez 1 point toutes les 2 secondes. Un indice coûte 150, une commande risquée (par ex. supprimer à l'aveugle) coûte 100. Rang : S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D en dessous.

Essayez ensuite `--level normal` et `--level hard`. `./outage list` montre tous les scénarios. `--seed 42` rejoue exactement la même partie.

**Voici ce que vous devez voir :**

![a ticket arrives](../../assets/screenshots/m1-02-02-e1-ticket.png)

<details>
<summary><b>Spoiler:</b> une partie complète, écran par écran (Garage Labs h1)</summary>

Le ticket arrive.

![Le ticket arrive](../../assets/screenshots/m1-02-08-h1-ticket.png)

`./outage check` : 3 contrôles sur 5 passent.

![/outage check` : 3 contrôles sur 5 passent](../../assets/screenshots/m1-02-09-h1-check-3of5.png)

Une panne corrigée : 4 sur 5.

![Une panne corrigée : 4 sur 5](../../assets/screenshots/m1-02-10-h1-mtu-fixed.png)

Deuxième panne corrigée - toujours 4 sur 5, il y en a une troisième.

![Deuxième panne corrigée - toujours 4 sur 5, il y en a une troisième](../../assets/screenshots/m1-02-11-h1-dns-fixed.png)

Tout est corrigé : RECOVERED, avec le temps et les points.

![Tout est corrigé : RECOVERED, avec le temps et les points](../../assets/screenshots/m1-02-12-h1-recovered.png)

Le post-mortem et `lab down`.

![Le post-mortem et `lab down](../../assets/screenshots/m1-02-13-h1-report-lab-down.png)

</details>

✅ **Vérification :** vous avez vu **RECOVERED!** (ou abandonné) et `./outage report` affiche le post-mortem.

---

## Partie 8 · L'écran web

Tout ce qui précède peut aussi se faire dans un navigateur sur votre PC.

```bash
./outage web --host 0.0.0.0
```

Il affiche une adresse comme :

```
OUTAGE-Bench web is running. Open:

  http://192.168.126.135:8765/?token=K7Q2M9XW4P
```

1. Copiez l'adresse **entière**, y compris `?token=…`, dans le navigateur de votre PC (Chrome, Edge …).
2. Le jeton est le mot de passe de cet écran. Tapez-le exactement ; il change à chaque lancement de `web`.
3. Gardez la fenêtre SSH ouverte pendant l'utilisation. Appuyez sur **Ctrl + C** dans celle-ci pour arrêter l'écran web.

L'écran web montre vos modèles, lance des parties d'IA, liste les résultats et prépare une soumission pour le classement.

**Voici ce que vous devez voir :**

![the web screen in a browser](../../assets/screenshots/m4-01-01-web-screen.png)

✅ **Vérification :** la page OUTAGE-Bench s'ouvre dans le navigateur de votre PC.

---

## Partie 9 · Faire jouer une IA locale gratuite

Aucune clé d'API payante n'est nécessaire. **Ollama** fait tourner gratuitement un petit modèle dans la VM. C'est plus lent qu'un modèle dans le cloud, mais cela ne coûte rien.

> Donnez d'abord plus de mémoire à la VM : arrêtez-la (`sudo poweroff`), réglez **Memory sur 12–16 Go** dans *VM Settings*, puis redémarrez-la.

**9-1 · Installer Ollama et télécharger un petit modèle** (environ 2,5 Go)

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

```bash
ollama pull qwen3:4b
```

**9-2 · Vérifier qu'OUTAGE-Bench le voit.** Les modèles locaux sont détectés automatiquement — ni clé, ni assistant.

```bash
./outage model list
```

Vous devez voir `qwen3:4b (Ollama)` marqué comme prêt (ready).

**9-3 · Le faire jouer un scénario**

```bash
./outage bench --model qwen3:4b --scenario e1 --seeds 1
```

Il indique combien de parties vont démarrer et demande `Start? [y/N]` → tapez `y`.

Ou choisissez dans une liste avec `./outage bench --pick`, ou cliquez sur **Run** dans l'écran web.

L'IA reçoit le même ticket et seulement quatre outils : lire le ticket, lire les alertes, lancer une commande sur un nœud, et soumettre un rapport. Elle joue avec les mêmes règles et le même score que vous. Une partie s'arrête après 60 appels d'outils ou 30 minutes.

> Les modèles cloud payants ou gratuits (Anthropic, OpenAI, Gemini, GitHub Models, Groq, OpenRouter …) s'ajoutent avec `./outage model add`. Les clés restent uniquement sur votre machine. Voir [07 Bench](../../07-Bench/README/README.fr.md).

**Voici ce que vous devez voir :**

![model list with an Ollama model ready](../../assets/screenshots/m3-01-01-model-list-ollama-ready.png)

✅ **Vérification :** la partie se termine par une ligne de résultat (récupéré ou non, temps, points).

---

## Partie 10 · Envoyer vos résultats au classement

Chaque partie terminée — la vôtre et celles de vos modèles — est enregistrée dans la VM. **Rien n'est envoyé tant que vous ne le décidez pas.**

1. Préparez le texte de soumission :

```bash
./outage submit
```

(`./outage submit --list` montre d'abord ce qui serait envoyé ; l'écran web a un bouton **Make a submission**.)

2. Copiez tout le texte affiché.
3. Sur GitHub, ouvrez le dépôt → **Issues → New issue → 📊 Result submission**, collez le texte dans le formulaire et envoyez-le.
4. Un bot revérifie tout (score, commandes enregistrées, aucune clé ni donnée privée) et ouvre une pull request. Quand le mainteneur la fusionne, votre résultat apparaît sur **[le classement](https://jongwooish.github.io/OUTAGE-Bench/)** avec un replay de chaque commande.

**Voici ce que vous devez voir :**

![the bot comment and the pull request](../../assets/screenshots/m4-01-02-bot-comment-and-pr.png)

✅ **Vérification :** le bot commente votre issue en indiquant que les résultats ont passé les contrôles.

---

## Partie 11 · Arrêter, sauvegarder et revenir

**Arrêter pour aujourd'hui :**

```bash
./outage lab down
```

```bash
sudo poweroff
```

**Revenir plus tard :** démarrez la VM dans VMware, connectez-vous en SSH (partie 5), puis :

```bash
cd OUTAGE-Bench
```

```bash
git pull
```

```bash
./outage lab up garage-labs
```

`git pull` récupère les derniers scénarios et correctifs.

---

## En cas de problème

| Ce que vous voyez | Que faire |
|---|---|
| `permission denied ... docker.sock` | Vous ne vous êtes pas déconnecté puis reconnecté après l'installation (6-3). Faites-le maintenant. |
| `ssh: connect ... timed out` | La VM est éteinte ou l'IP a changé. Lancez `ip -br a` dans la fenêtre VMware. |
| Des lignes manquent après un collage | Collez **une ligne à la fois**. |
| La page web ne s'ouvre pas sur le PC | L'avez-vous lancé avec `--host 0.0.0.0` ? L'IP est-elle celle de la VM ? La partie `?token=…` est-elle complète ? |
| `Health` n'est pas 4/4 | Lancez `./outage lab reset`. |
| Le disque est plein | `df -h` pour voir ; `docker system prune` libère les anciennes images. |
| Autre chose | Revenez à un instantané, ou voyez [08 Dépannage](../../08-Troubleshooting/README/README.fr.md). |

Plus : [02 Utilisation](../../02-How-to-Use/README/README.fr.md) (toutes les commandes) · [07 Bench](../../07-Bench/README/README.fr.md) (modèles d'IA)
