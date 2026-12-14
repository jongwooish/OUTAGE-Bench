[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 02 · Utilisation

> 🚧 Les commandes marquées *prévu* arrivent pendant le développement de la v0.1. Lancez chaque commande depuis le dossier du dépôt (`~/OUTAGE-Bench`), **une ligne à la fois**.

## Disponible maintenant — la commande `outage`

| Commande | Ce qu'elle fait |
|---|---|
| `./outage list` | liste les entreprises et les scénarios (seulement les tickets, jamais les causes) |
| `./outage lab up [company]` | construit une entreprise virtuelle et attend qu'elle soit saine |
| `./outage lab down` · `lab reset` · `lab status` | la supprime · la reconstruit proprement · affiche son état |
| `./outage play <company> --level easy\|normal\|hard` | réinitialise l'entreprise, casse quelque chose à ce niveau, affiche le ticket |
| `./outage play <company> --scenario e1 --seed 42` | joue un scénario précis ; la même graine donne la même partie |
| `./outage check` | demande au correcteur : rétabli ? (affiche les vérifications encore rouges) |
| `./outage hint` | affiche l'indice suivant (−150 points chacun) |
| `./outage giveup` | termine la partie et affiche la cause |
| `./outage report` | affiche le postmortem de la dernière partie terminée |
| `./outage shell <node>` | ouvre un shell sur un nœud (pc1, gw, sw, web, dns, db) |
| `./outage run <node> <commande>` | lance une commande sur un nœud (enregistrée) |
| `./outage status` | affiche la partie en cours |
| `./outage model add` · `model list` · `model remove --name <nom>` | ajoute des modèles d'IA avec un assistant (sans code), les liste, en retire un |
| `./outage bench --pick` | coche jusqu'à 10 modèles et les fait jouer |
| `./outage bench --model <nom> --scenario e1 --seeds 1,2,3` | lance les modèles, scénarios et graines choisis |
| `./outage mcp` | sert les quatre outils en MCP pour des agents externes |
| `./outage web` | écran web : modèles, parties, résultats, soumission (`--host 0.0.0.0` pour l'ouvrir depuis le PC qui fait tourner la VM) |
| `./outage submit` | regroupe les parties terminées pour le classement (`--list` pour les voir d'abord) |

### Score

| Règle | Valeur |
|---|---|
| Départ | 1000 points |
| Temps gratuit | 🟢 easy 5 min · 🟡 normal 10 min · 🔴 hard 15 min |
| Ensuite | −1 point toutes les 2 secondes |
| Chaque indice | −150 points |
| Chaque commande risquée | −100 points |
| Rang | S ≥ 900 · A ≥ 750 · B ≥ 600 · C ≥ 400 · D en dessous · F abandon |

Si le laboratoire est reconstruit pendant une partie (`lab up` / `lab reset`), la partie ne compte pas.

Les commandes lancées via `./outage shell` ou `./outage run` sont enregistrées dans la chronologie du postmortem. Chaque partie tire son plan d'adressage et son domaine de la graine ; utilisez `--seed` pour rejouer la même partie.

## À quoi ressemble une partie

Un ticket arrive, et `./outage check` montre les contrôles encore rouges :

![À quoi ressemble une partie](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

Et quand tout est vert - temps, indices et points :

![RECOVERED](../../assets/screenshots/m1-01-07-recovered-score.png)

## Bases du laboratoire (v0.0)

| Commande | Ce qu'elle fait |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | installe Docker et containerlab |
| `bash lab/02-smoke-test/deploy.sh` | démarre deux routeurs virtuels |
| `bash lab/02-smoke-test/verify.sh` | vérifie le laboratoire (attendu : PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | supprime le laboratoire |
| `bash lab/03-first-outage/break.sh` | lance la panne d'entraînement |
| `bash lab/03-first-outage/check.sh` | vérifie votre correction et affiche le temps |

## Prévu (v0.1)

| Commande | Ce qu'elle fera |
|---|---|
| `outage play --random` | intervention aléatoire : entreprise et panne inconnues |
