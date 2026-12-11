[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 🚨 OUTAGE-Bench

### 3 h du matin. Le bipeur hurle. Qui répare en premier ?

> 🚧 **En cours de développement — préparation de la v0.1.**
> Aujourd'hui, vous pouvez jouer à Garage Labs (5 scénarios difficiles), faire résoudre les mêmes pannes par des modèles d'IA et soumettre les résultats au classement. Voir le **démarrage rapide** ci-dessous.

🏆 **Classement :** [https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)

**OUTAGE-Bench** est un **simulateur de pannes d'infrastructure et un benchmark pour l'IA**.
Il construit le réseau d'une entreprise virtuelle, **casse quelque chose exprès**, puis laisse des humains et des modèles d'IA tenter la réparation dans les mêmes conditions.

- 🧑‍💻 **Pour les humains :** un terrain d'entraînement à l'astreinte — chronomètre, score, rang et post-mortem automatique.
- 🤖 **Pour les modèles d'IA :** un examen — le même ticket, les mêmes outils et le même correcteur pour chaque modèle, avec un classement public.

## 🧭 Fonctionnement

```
 ① Entreprise virtuelle  routeurs, commutateurs, web, DNS, BDD ... (containerlab)
 ② Scénario              quoi casser et comment vérifier (un fichier YAML par panne)
 ③ Moteur                réinitialiser → injecter la panne → lancer le chrono
 ④ Ticket                « Le site web ne s'ouvre plus »  ← c'est tout ce que reçoit le joueur
 ⑤ Joueur                un humain (SSH) ou une IA (4 outils MCP)
 ⑥ Correcteur            est-ce vraiment réparé ? → arrêter le chrono
 ⑦ Résultat              score, rang, post-mortem → classement
```

## 🏢 Les quatre entreprises

| Entreprise | Taille | Thème |
|---|---|---|
| 🏠 Garage Labs | petite startup | serveurs et services |
| 🏢 Nightshift Corp. | siège + agence | routage et commutation |
| 🏫 Maple High | lycée | DHCP, VLAN, annuaire |
| 🖥 CloudNine Hosting | centre de données | redondance et pannes en cascade |

Cinq scénarios par entreprise (2 faciles, 2 normaux, 1 difficile), **20 au total**. La structure de chaque entreprise est fixe ; les détails comme les plages IP, les noms d'hôtes et l'emplacement exact de la panne changent selon une **graine (seed)**, donc impossible d'apprendre les réponses par cœur.

## 📊 Notation

✅ rétabli · ⏱ temps · 🔍 nombre de commandes · ⚠️ **actions risquées** (pénalité) · 🧠 justesse de la cause racine · 💰 coût par scénario (IA)

Réparer la panne en cassant autre chose n'est pas une victoire nette. OUTAGE-Bench repère le « réparé, mais dangereusement ».

## 🤖 Modèles d'IA

- **Top 10 recommandé :** les dix modèles ayant les meilleurs scores sur OUTAGE-Bench lui-même. Mis à jour automatiquement à la sortie de nouveaux modèles ou versions.
- **Apportez votre modèle :** ajoutez n'importe quel modèle avec un assistant ou l'écran web — sans coder. Les modèles locaux (Ollama, LM Studio) sont détectés automatiquement.
- Choisissez **jusqu'à 10 modèles par session** et comparez-les côte à côte.
- Chaque résultat enregistre l'**identifiant exact et figé du modèle**, les réglages, la date et la version du pack de scénarios. Les alias comme `latest` ne sont jamais utilisés.

## 🚀 Démarrage rapide (disponible maintenant)

Il vous faut VMware Workstation et une VM Debian 13 (4 vCPU, 8 Go de RAM, 60 Go de disque ou plus).

```bash
git clone https://github.com/jongwooish/OUTAGE-Bench.git
cd OUTAGE-Bench
bash lab/01-host-setup/setup-host.sh   # Docker + containerlab
# déconnectez-vous puis reconnectez-vous, ensuite :
bash lab/02-smoke-test/deploy.sh        # deux routeurs virtuels
bash lab/02-smoke-test/verify.sh        # attendu : PASS 6 / FAIL 0
bash lab/03-first-outage/break.sh       # votre première panne
```

Ensuite, construisez votre première entreprise virtuelle et jouez :

```bash
./outage lab up garage-labs            # attendu : Health 4/4
./outage play garage-labs --level easy # un ticket arrive
./outage check                         # réparé ?
```

Guide pas à pas : [Configuration](../docs/06-Configuration/README/README.fr.md)

## 🗺 Feuille de route

| Étape | Contenu | État |
|---|---|---|
| M0 | Squelette du dépôt, base du laboratoire | ✅ terminé |
| M1 | Moteur de laboratoire + Garage Labs + CLI pour humains | ✅ terminé |
| M2 | Format des scénarios, graines, notation, post-mortem + 5 scénarios | ✅ terminé |
| M3 | Connexion IA (MCP), assistant de configuration, détection d'IA locale, jusqu'à 10 modèles | 🟢 en cours |
| M4 | Écran web, soumission des résultats, classement, visionneuse de replays | 🟢 en cours |
| M5 | Les 3 autres entreprises + 15 scénarios + vraies alertes | ⬜ |
| M6 | Automatisation des nouveaux modèles, premier passage officiel → **sortie v0.1** | ⬜ |

## 🏷 Versions

Les versions sont séparées **uniquement par les GitHub Releases** (pas de dossiers par version).

- `v0.1` — première version avec toutes les fonctionnalités
- `v0.1.1`, `v0.1.2` … — petites corrections
- `v0.2`, `v0.3` … — changements de modèles (**automatiques**) ou changements majeurs

## 📚 Documentation

| | |
|---|---|
| [01 Bien démarrer](../docs/01-Get-Started/README/README.fr.md) | [06 Configuration](../docs/06-Configuration/README/README.fr.md) |
| [02 Utilisation](../docs/02-How-to-Use/README/README.fr.md) | [07 Benchmark](../docs/07-Bench/README/README.fr.md) |
| [03 Guide des scénarios](../docs/03-Scenario-Guide/README/README.fr.md) | [08 Dépannage](../docs/08-Troubleshooting/README/README.fr.md) |
| [04 Concepts](../docs/04-Concepts/README/README.fr.md) | [09 Référence](../docs/09-Reference/README/README.fr.md) |
| [05 Architecture](../docs/05-Architecture/README/README.fr.md) | [Journal des modifications](../CHANGELOG/README/README.fr.md) |

## 🛡 Sécurité

Les joueurs IA exécutent des commandes **uniquement à l'intérieur de l'entreprise virtuelle isolée**. Le laboratoire est séparé de l'hôte et d'Internet, et les commandes sont limitées en portée, en durée et en nombre.

## 👤 Auteur

Scénarios conçus par **Jongwoo Yun** — Gold Medalist, IT Network Systems, 2026 Gyeonggi Provincial Skills Competition (South Korea)
(médaillé d'or, Systèmes de réseaux informatiques, Concours des métiers 2026 de la province de Gyeonggi, Corée du Sud)

## 📄 Licence

[MIT](../LICENSE)

## 📝 Comment rédiger une issue

Vous avez trouvé un bug, une idée de scénario ou un modèle à tester ? Ouvrez une issue, cela aide beaucoup.

**1. Cherchez d'abord.** Parcourez les [issues existantes](https://github.com/jongwooish/OUTAGE-Bench/issues) pour voir si quelqu'un l'a déjà signalé.

**2. Choisissez le bon formulaire.** Allez dans **Issues → New issue** et choisissez :

| Formulaire | Quand |
|---|---|
| 🐞 Bug report | quelque chose ne fonctionne pas comme indiqué |
| 🧩 Scenario idea | vous voulez proposer un scénario de panne |
| 🤖 Model test request | vous voulez faire tester un modèle sans pouvoir le lancer vous-même |
| 📊 Result submission | vous voulez votre résultat de benchmark au classement |
| 🧑‍💻 Human record | vous voulez votre record dans la ligue humaine |

**3. Écrivez un titre clair.** `[zone] ce qui s'est passé` — par exemple `[lab/02-smoke-test] verify.sh indique qu'OSPF n'est pas Full`.

**4. Donnez ce qu'il faut pour reproduire** (pour un bug) :
- la commande lancée et le message d'erreur **complet** (copiez le texte, pas seulement une capture)
- ce que vous attendiez
- votre environnement :

```bash
grep PRETTY_NAME /etc/os-release
nproc; free -h | head -n2
docker --version
containerlab version | head -n 8
```

**5. Ajoutez des captures si elles aident.** Floutez d'abord toute information personnelle.

**6. Un problème par issue.** Deux problèmes différents → deux issues.

> ⚠️ **Ne collez jamais** de clé d'API, de mot de passe, de jeton ni les adresses IP réelles de votre réseau. Les adresses du laboratoire comme `10.0.12.1` ne posent pas de problème.
> Problèmes de sécurité : n'ouvrez pas d'issue publique — voir [SECURITY.md](../.github/SECURITY.md).

Plus de détails : [Guide des issues](../.github/issue-guide/README/README.fr.md)
