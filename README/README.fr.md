<div align="center">

# 🚨 OUTAGE-Bench

### 3 h du matin. Le bipeur hurle. Qui répare en premier ?

**Un simulateur de pannes d'infrastructure et un benchmark d'IA.** Il construit une entreprise virtuelle, casse quelque chose exprès, et laisse des personnes et des modèles d'IA le réparer avec les mêmes règles.

[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

![Status](https://img.shields.io/badge/release-v0.1-brightgreen?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-stdlib%20only-3776AB?style=for-the-badge&logo=python&logoColor=white) ![containerlab](https://img.shields.io/badge/containerlab-labs-0B7DBE?style=for-the-badge) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Debian](https://img.shields.io/badge/Debian-13-A81D33?style=for-the-badge&logo=debian&logoColor=white) ![VMware](https://img.shields.io/badge/Tested%20on-VMware%20Workstation-607078?style=for-the-badge&logo=vmware&logoColor=white) ![Languages](https://img.shields.io/badge/docs-6%20languages-8A2BE2?style=for-the-badge) [![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](../LICENSE)

[🏆 Classement](https://jongwooish.github.io/OUTAGE-Bench/) · [🌐 Codespaces](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1) · [📖 Pas à pas](../docs/10-Step-by-Step/README/README.fr.md) · [Documentation](#-documentation) · [Journal des modifications](../CHANGELOG/README/README.fr.md) · [Signaler un problème](https://github.com/jongwooish/OUTAGE-Bench/issues/new/choose)

</div>

<p align="center"><img src="../docs/assets/demo.gif" alt="Une partie d'OUTAGE-Bench : ticket, contrôle, correction, RECOVERED" width="760"></p>

> 🎉 **v0.1 — la première version.**
> Quatre entreprises et 20 scénarios difficiles, personnes et modèles d'IA avec les mêmes règles, un classement avec replays — dans VMware, dans votre navigateur (Codespaces) ou en application Windows. CloudNine Hosting est nouvelle et encore 🧪 en test.

## Sommaire

- [Choisir comment commencer](#-choisir-comment-commencer)
- [Fonctionnement](#-fonctionnement)
- [Composants principaux](#-composants-principaux)
- [Les quatre entreprises](#-les-quatre-entreprises)
- [Score](#-score)
- [Modèles d'IA](#-modèles-dia)
- [Démarrage rapide](#-démarrage-rapide)
- [Soumettre au classement](#-soumettre-au-classement)
- [Documentation](#-documentation)
- [Structure du projet](#-structure-du-projet)
- [Feuille de route](#-feuille-de-route)
- [Sécurité](#-sécurité)
- [Comment rédiger une issue](#-comment-rédiger-une-issue)
- [Contribuer](#-contribuer)
- [Citation](#-citation)
- [Licence et auteur](#-licence-et-auteur)

---

## 🧭 Choisir comment commencer

| Je veux… | Commencer ici | Il faut |
|---|---|---|
| **Tout installer depuis zéro, lentement** | [📖 10 · Pas à pas](../docs/10-Step-by-Step/README/README.fr.md) | un PC avec 16 Go de RAM, VMware Workstation |
| Réparer des pannes moi-même, chronométré | [Démarrage rapide](#-démarrage-rapide) → [02 Utilisation](../docs/02-How-to-Use/README/README.fr.md) | une VM Debian 13 |
| Faire jouer des modèles d'IA (IA locale gratuite aussi) | [07 Benchmark](../docs/07-Bench/README/README.fr.md) | la VM ; Ollama ou une clé d'API |
| Connecter mon propre agent | [07 Benchmark → MCP](../docs/07-Bench/README/README.fr.md) | un agent qui parle MCP |
| Juste voir les résultats | [🏆 Classement](https://jongwooish.github.io/OUTAGE-Bench/) | un navigateur |
| Jouer dans le navigateur, ou avec une application Windows | [🌐 / 🪟 11 · Navigateur et Windows](../docs/11-Browser-and-Windows/README/README.fr.md) | un compte GitHub, ou Windows 10/11 |

## 🔄 Fonctionnement

```
 ① Entreprise virtuelle  routeurs, commutateurs, web, DNS, BD ... (containerlab)
 ② Scénario              quoi casser et comment vérifier (un fichier TOML par panne)
 ③ Moteur                réinitialiser → injecter la panne → lancer le chrono
 ④ Ticket                « Le site ne s'ouvre pas »  ← tout ce que reçoit le joueur
 ⑤ Joueur                une personne (shell) ou une IA (4 outils, MCP)
 ⑥ Vérificateur          est-ce vraiment réparé ? → arrêter le chrono
 ⑦ Résultat              score, rang, post-mortem → classement
```

| Un labo démarré en bonne santé | L'écran web |
|---|---|
| ![Un labo démarré en bonne santé](../docs/assets/screenshots/m5-01-01-nightshift-lab-up.png) | ![L'écran web](../docs/assets/screenshots/m4-01-01-web-screen.png) |

## 🧩 Composants principaux

| Composant | Ce que c'est | Où |
|---|---|---|
| **Entreprises virtuelles** | topologies containerlab de vrais logiciels : routeurs FRR, un commutateur, nginx, BIND9, PostgreSQL, des PC de bureau | [`companies/`](../companies) |
| **Scénarios** | un fichier TOML par panne : le ticket, la panne, les contrôles cachés, les indices et la réponse, avec des adresses tirées d'une graine | [`data/scenarios/`](../data/scenarios) |
| **Moteur** | la commande `outage` : construire, casser, chronométrer, vérifier, noter, enregistrer et écrire le post-mortem | [`engine/`](../engine) |
| **Harnais de benchmark** | le même jeu pour l'IA : quatre outils, la boucle d'agent, les connexions aux modèles, jusqu'à 10 modèles par session, un serveur MCP | [`bench/`](../bench) |
| **Écran web** | `./outage web` : modèles, parties, résultats et soumissions dans votre navigateur | [`bench/web_ui/`](../bench/web_ui) |
| **Classement** | résultats vérifiés, reconstruits automatiquement et publiés avec le replay de chaque commande | [`data/results/`](../data/results) · [`site/`](../site) |
| **Labos d'entraînement** | installation de l'hôte, test à deux routeurs et première panne d'entraînement | [`lab/`](../lab) |

## 🏢 Les quatre entreprises

| Entreprise | Taille | Thème | État |
|---|---|---|---|
| 🏠 Garage Labs | petite start-up | serveurs et services | ✅ jouable |
| 🏢 Nightshift Corp. | siège + agence | routage et commutation | ✅ jouable |
| 🏫 Maple High | lycée | DHCP, VLAN, annuaire | ✅ jouable |
| 🖥 CloudNine Hosting | centre de données | redondance et pannes en cascade | 🧪 en test |

Cinq scénarios par entreprise (2 easy, 2 normal, 1 hard), **20 au total**. La structure de chaque entreprise est fixe ; les détails comme les plages IP, les noms d'hôtes et l'emplacement exact de la panne changent avec une **graine** : impossible d'apprendre les réponses par cœur.

## 📊 Score

| Règle | Valeur |
|---|---|
| Départ | 1000 points |
| Temps gratuit | 🟢 easy 5 min · 🟡 normal 10 min · 🔴 hard 15 min |
| Après le temps gratuit | −1 point toutes les 2 secondes |
| Chaque indice | −150 points |
| Chaque commande risquée | −100 points |
| Rang | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D en dessous · F abandon |

Réparer la panne en cassant autre chose n'est pas une victoire propre. OUTAGE-Bench repère le « réparé, mais dangereusement ».

## 🤖 Modèles d'IA

- **Top 10 recommandé :** les dix modèles qui obtiennent les meilleurs scores sur OUTAGE-Bench, tenus à jour à chaque nouveau modèle ou nouvelle version.
- **Apportez votre modèle :** ajoutez n'importe quel modèle avec un assistant ou l'écran web — sans coder. Les modèles locaux (Ollama, LM Studio) sont détectés automatiquement et ne coûtent rien.
- Choisissez **jusqu'à 10 modèles par session** et comparez-les côte à côte.
- Chaque résultat enregistre **l'identifiant exact et figé du modèle**, les réglages, la date et la version du pack de scénarios. Les alias comme `latest` ne sont jamais utilisés.

## 🚀 Démarrage rapide

Il vous faut une VM Debian 13 (4 vCPU, 8 Go de RAM, 60 Go de disque ou plus). Nouveau avec VMware ou Debian ? Suivez plutôt **[10 · Pas à pas](../docs/10-Step-by-Step/README/README.fr.md)**.

Lancez les commandes **une ligne à la fois** :

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab, puis déconnexion et reconnexion
./outage lab up garage-labs            # attendu : Health 4/4
./outage play garage-labs --level easy # un ticket arrive, le chrono démarre
./outage check                         # quels contrôles sont encore rouges ?
./outage shell pc1                     # enquêter et réparer
./outage report                        # post-mortem
```

Faire jouer une IA locale gratuite sur la même panne :

```bash
./outage model list                    # les modèles Ollama apparaissent d'eux-mêmes
./outage bench --pick                  # cochez jusqu'à 10 modèles
./outage web --host 0.0.0.0            # ou faites tout dans votre navigateur
```

## 🏆 Soumettre au classement

1. `./outage submit` regroupe vos parties terminées (les vôtres et celles de vos modèles) en un seul texte. Rien ne quitte votre PC avant cela.
2. Collez-le dans le formulaire d'issue **📊 Result submission**.
3. Un bot revérifie le score, les commandes enregistrées et le pack de scénarios, refuse les clés ou données privées, et ouvre une pull request.
4. Après la fusion, le résultat apparaît sur le **[classement](https://jongwooish.github.io/OUTAGE-Bench/)** avec un replay.

| Badge | Signification |
|---|---|
| ✅ Officiel | exécuté par l'automatisation officielle |
| 🔁 Reproduit | un résultat communautaire relancé officiellement avec un résultat proche |
| 🟡 Communauté | a passé les contrôles automatiques |
| 📐 Référence | les parties du concepteur des scénarios (non classées) |

## 📚 Documentation

| Document | Contenu |
|---|---|
| [01 · Bien démarrer](../docs/01-Get-Started/README/README.fr.md) | ce qu'il faut et ce qui fonctionne aujourd'hui |
| [02 · Utilisation](../docs/02-How-to-Use/README/README.fr.md) | toutes les commandes `outage` et les règles de score |
| [03 · Guide des scénarios](../docs/03-Scenario-Guide/README/README.fr.md) | entreprises, scénarios et niveaux de difficulté |
| [04 · Concepts](../docs/04-Concepts/README/README.fr.md) | les idées derrière le projet |
| [05 · Architecture](../docs/05-Architecture/README/README.fr.md) | comment le moteur, le vérificateur et le benchmark s'emboîtent |
| [06 · Configuration](../docs/06-Configuration/README/README.fr.md) | la référence d'installation courte |
| [07 · Benchmark](../docs/07-Bench/README/README.fr.md) | modèles d'IA, les quatre outils, MCP, soumissions, ligues |
| [08 · Dépannage](../docs/08-Troubleshooting/README/README.fr.md) | vrais problèmes rencontrés pendant la construction |
| [09 · Référence](../docs/09-Reference/README/README.fr.md) | fichiers, formats et réglages |
| [10 · Pas à pas](../docs/10-Step-by-Step/README/README.fr.md) | **d'un PC vide au classement, lentement, avec VMware** |
| [11 · Navigateur et Windows](../docs/11-Browser-and-Windows/README/README.fr.md) | **GitHub Codespaces, l'application Windows et les runs officiels** |
| [Journal des modifications](../CHANGELOG/README/README.fr.md) | ce qui a changé |

## 🗂 Structure du projet

```text
OUTAGE-Bench/
├── outage            ← la commande que vous lancez
├── engine/           ← moteur de jeu : labos, scénarios, chrono, vérificateur, score, enregistreur, post-mortem, résultats
├── bench/            ← benchmark d'IA : quatre outils, boucle d'agent, fournisseurs, assistant de modèles, serveur MCP, écran web
├── companies/        ← entreprises virtuelles (topologies containerlab et configurations)
├── data/
│   ├── scenarios/    ← un fichier TOML par panne
│   └── results/      ← résultats acceptés du classement (officiel, communauté, humain)
├── site/             ← pages du classement et du replay (GitHub Pages)
├── lab/              ← installation de l'hôte, test de fumée, première panne d'entraînement
├── windows/              ← application Windows (lanceur PowerShell, compilé en .exe à la release)
├── .devcontainer/        ← édition navigateur (GitHub Codespaces)
├── examples/         ← comment écrire votre propre scénario
├── tools/            ← contrôles et générateurs : docs, scénarios, confidentialité, résultats, site
├── tests/            ← tests unitaires (bibliothèque standard uniquement)
├── docs/             ← documentation en 6 langues
├── CHANGELOG/        ← journal des modifications en 6 langues
└── .github/          ← formulaires d'issue, guide des issues, CI, bot de soumission, Pages
```

## 🗺 Feuille de route

| Étape | Contenu | État |
|---|---|---|
| M0 | Squelette du dépôt, base du labo | ✅ fait |
| M1 | Moteur de labo + Garage Labs + CLI pour les personnes | ✅ fait |
| M2 | Format des scénarios, graines, score, post-mortem + 5 scénarios | ✅ fait |
| M3 | Connexion IA (MCP), assistant, détection d'IA locale, jusqu'à 10 modèles | ✅ fait |
| M4 | Écran web, soumission des résultats, classement, lecteur de replay | ✅ fait |
| M5 | 3 entreprises restantes + 15 scénarios + vraies alertes | ✅ fait |
| M6 | Automatisation des nouveaux modèles, éditions navigateur et Windows, premier run officiel → **sortie v0.1** | ✅ fait |

Les versions sont publiées **uniquement via les GitHub Releases** (pas de dossiers de version) : `v0.1` première sortie · `v0.1.x` petites corrections · `v0.2`, `v0.3` … changements de modèles (**automatiques**) ou gros changements.

## 🛡 Sécurité

Les joueurs IA lancent des commandes **uniquement dans l'entreprise virtuelle isolée**. Le labo est séparé de l'hôte et d'internet, et les commandes sont limitées en portée, en temps et en nombre. Les clés d'API restent sur votre machine et ne sont jamais écrites dans les résultats.

## 📝 Comment rédiger une issue

Vous avez trouvé un bug, une idée de scénario, ou voulez qu'un modèle soit testé ? Ouvrez une issue — n'importe laquelle des 6 langues convient.

**1. Cherchez d'abord.** Parcourez les [issues existantes](https://github.com/jongwooish/OUTAGE-Bench/issues) et [08 Dépannage](../docs/08-Troubleshooting/README/README.fr.md).

**2. Choisissez le bon formulaire.** Allez dans **Issues → New issue** et choisissez :

| Formulaire | Quand |
|---|---|
| 🐞 Bug report | quelque chose ne marche pas comme documenté |
| 🧩 Scenario idea | vous voulez proposer un scénario de panne |
| 🤖 Model test request | vous voulez faire tester un modèle sans pouvoir le lancer vous-même |
| 📊 Result submission | vous voulez votre résultat sur le classement |
| 🧑‍💻 Human record | vous voulez votre propre record dans la ligue humaine |

**3. Écrivez un titre clair.** `[zone] ce qui s'est passé` — par exemple `[lab/02-smoke-test] verify.sh indique OSPF pas Full`.

**4. Donnez ce qu'il faut pour reproduire** (bugs) :
- la commande lancée et le message d'erreur **complet** (copiez le texte, pas seulement une capture)
- ce que vous attendiez
- votre environnement :

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. Ajoutez des captures si elles aident.** Floutez d'abord tout ce qui est personnel. **6. Un problème par issue.**

> ⚠️ **Ne collez jamais** de clés d'API, mots de passe, jetons ou les vraies adresses IP de votre réseau. Les adresses du labo comme `10.0.12.1` ne posent pas de problème.
> Problèmes de sécurité : n'ouvrez pas d'issue publique — voir [SECURITY.md](../.github/SECURITY.md).

Plus de détails : [Guide des issues](../.github/issue-guide/README/README.fr.md)

## 🤝 Contribuer

- **Idées de scénarios** — utilisez le formulaire 🧩 *Scenario idea*, ou écrivez-en un avec [`examples/custom-scenario`](../examples/custom-scenario) et vérifiez-le avec `python3 tools/check_scenarios.py`.
- **Traductions** — chaque document existe en 6 langues ; les corrections sont les bienvenues.
- **Code** — Python de la bibliothèque standard uniquement. Lancez `python3 -m unittest`, `python3 tools/check_docs.py` et `python3 tools/privacy_check.py` avant une pull request. Voir [CONTRIBUTING.md](../.github/CONTRIBUTING.md).

## 📑 Citation

Si vous utilisez OUTAGE-Bench dans un article ou un rapport :

```bibtex
@software{outage_bench,
  author = {Yun, Jongwoo},
  title  = {OUTAGE-Bench: an infrastructure outage simulator and AI benchmark},
  year   = {2026},
  url    = {https://github.com/jongwooish/OUTAGE-Bench}
}
```

## 📄 Licence et auteur

- Code et documentation : [Licence MIT](../LICENSE) © 2026 Jongwoo Yun.
- Construit avec [containerlab](https://containerlab.dev), [FRR](https://frrouting.org), nginx, BIND9 et PostgreSQL — chacun garde sa propre licence.

**Jongwoo Yun** — [@jongwooish](https://github.com/jongwooish) · scénarios conçus par un médaillé d'or, IT Network Systems, concours de compétences de la province de Gyeonggi 2026 (Corée du Sud).
Voir aussi [Kubernetes: ONCE UPON AN ESCAPE](https://github.com/jongwooish/Kubernetes-ONCE-UPON-AN-ESCAPE), [SteamOS-Unattended](https://github.com/jongwooish/SteamOS-Unattended) et [Claude-Squeeze](https://github.com/jongwooish/Claude-Squeeze).
