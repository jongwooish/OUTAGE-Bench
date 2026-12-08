[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 02 · Utilisation

> 🚧 Les commandes marquées *prévu* arrivent pendant le développement de la v0.1.

## Disponible maintenant

| Commande | Rôle |
|---|---|
| `bash lab/01-host-setup/setup-host.sh` | installe Docker et containerlab |
| `bash lab/02-smoke-test/deploy.sh` | démarre deux routeurs virtuels |
| `bash lab/02-smoke-test/verify.sh` | vérifie le laboratoire (attendu PASS 6 / FAIL 0) |
| `bash lab/02-smoke-test/destroy.sh` | supprime le laboratoire |
| `bash lab/03-first-outage/break.sh` | lance la panne d'entraînement |
| `bash lab/03-first-outage/check.sh` | vérifie votre réparation et affiche le temps |

## Prévu (v0.1)

| Commande | Rôle |
|---|---|
| `outage lab up <entreprise>` | démarrer une entreprise virtuelle |
| `outage play <entreprise> --level easy` | jouer un scénario |
| `outage play --random` | intervention au hasard : entreprise et panne inconnues |
| `outage hint` | afficher l'indice suivant (coûte des points) |
| `outage check` | demander au correcteur si c'est réparé |
| `outage report` | afficher le post-mortem |
| `outage model add` | ajouter un modèle d'IA avec un assistant (sans coder) |
| `outage bench --pick` | choisir jusqu'à 10 modèles et lancer le benchmark |
| `outage web` | ouvrir l'écran web dans le navigateur |
