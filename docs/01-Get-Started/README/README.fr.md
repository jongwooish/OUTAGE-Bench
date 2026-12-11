[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 01 · Bien démarrer

> 🚧 OUTAGE-Bench prépare la v0.1. Cette page décrit ce que vous pouvez faire dès aujourd'hui.

## Ce qu'il vous faut

| Élément | Minimum | Recommandé |
|---|---|---|
| Virtualisation | VMware Workstation | VMware Workstation |
| OS invité | Debian 13 (amd64) | Debian 13 (amd64) |
| CPU | 4 vCPU | 6–8 vCPU |
| Mémoire | 8 Go | 16 Go |
| Disque | 60 Go | 100 Go |
| Réseau | NAT avec accès à Internet | NAT avec accès à Internet |

> Testé : le test de fumée a fonctionné sur une VM avec seulement 2 vCPU et 2 Go de RAM (Debian 13.2, Docker 29.10, containerlab 0.83). Les entreprises complètes demanderont le minimum ci-dessus.

## Ce qui fonctionne aujourd'hui

1. **Préparation de l'hôte** — Docker Engine et containerlab sur Debian 13.
2. **Test de fumée** — deux routeurs virtuels qui parlent OSPF, vérifiés automatiquement.
3. **Première panne** — une petite panne d'entraînement avec ticket, indices et réponse.

## Ensuite

- Première fois avec VMware ou Debian ? Commencez ici, lentement : [10 · Pas à pas](../../../docs/10-Step-by-Step/README/README.fr.md)
- Suivez le guide pas à pas : [06 Configuration](../../../docs/06-Configuration/README/README.fr.md)
- Découvrez les idées du projet : [04 Concepts](../../../docs/04-Concepts/README/README.fr.md)
