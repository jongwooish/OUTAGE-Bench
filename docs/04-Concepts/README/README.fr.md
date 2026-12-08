[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 04 · Concepts

## En une phrase
Construire le réseau d'une entreprise, le casser exprès, laisser humains et IA le réparer dans les mêmes conditions, et publier qui répare le mieux.

## L'analogie du centre d'examen de mécanique

| Centre d'examen | OUTAGE-Bench |
|---|---|
| 🚗 voiture d'examen | entreprise virtuelle |
| 🃏 carte de panne (« débrancher un fil ») | scénario |
| 🧑‍⚖️ examinateur qui remet la voiture en état puis la casse | moteur |
| 🔍 inspecteur qui essaie de démarrer la voiture | correcteur |
| 📹 vidéosurveillance | enregistreur (chaque commande est journalisée) |
| 🧰 boîte à outils du robot | 4 outils MCP pour l'IA |
| 📋 tableau d'affichage | classement |

## Idées clés

**Benchmark** — chaque joueur reçoit la même entreprise, la même panne et le même correcteur. C'est la seule façon de comparer les scores.

**Isolation** — les IA agissent uniquement dans l'entreprise virtuelle. Elles ne peuvent toucher ni l'hôte ni Internet.

**Graine** — comme la graine d'un monde dans un jeu : la même graine crée toujours le même problème. Tous les modèles d'une saison utilisent les mêmes graines ; les humains qui s'entraînent en reçoivent une nouvelle à chaque fois.

**Versions figées** — les résultats nomment toujours l'identifiant exact du modèle, jamais un alias comme `latest`.

**Registre public** — les résultats sont des fichiers JSON dans ce dépôt. Tout le monde peut les lire ; les nouveaux résultats arrivent par des pull requests relues.

**Automatisation** — quand un nouveau modèle ou une nouvelle version apparaît, le dépôt le détecte, lance le benchmark après approbation, met à jour le Top 10 et publie une nouvelle version.
