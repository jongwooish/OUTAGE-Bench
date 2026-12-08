[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 09 · Référence

> 🚧 Brouillon. Les noms des champs seront fixés pendant le développement de la v0.1.

## Fichier de scénario (brouillon)

Un fichier YAML décrit une panne.

```yaml
id: garage-labs/dns-typo
difficulty: easy
requires: [dns]
ticket: "Je n'arrive pas à joindre notre adresse interne."
inject:         # exécuté discrètement par le moteur
  - node: dns
    run: "<insérer une faute dans le fichier de zone> && rndc reload"
randomize: [hostname, typo_position]
check:          # le test du correcteur
  - node: pc1
    run: "dig +short web.garage.lan"
    expect: "{{ web_ip }}"
risky_actions:  # pénalités
  - "systemctl stop named"
hints:
  - "Vérifiez si la résolution de noms fonctionne."
  - "Validez la syntaxe du fichier de zone."
  - "Regardez le numéro de ligne indiqué par named-checkzone."
rootcause: "Une faute dans le fichier de zone a empêché son chargement (SERVFAIL)."
postmortem:
  prevention: "Lancer named-checkzone automatiquement avant de déployer une modification de zone."
```

## Politique de versions

| Version | Quand | Qui |
|---|---|---|
| `v0.1` | première version avec toutes les fonctionnalités | mainteneur |
| `v0.1.x` | petites corrections | mainteneur |
| `v0.2+` | changements de modèles dans le Top 10 | **automatique** (après approbation) |
| `v0.2+` | changements majeurs (fonctionnalités, entreprises, saisons) | mainteneur |

Il n'y a pas de dossiers par version. Chaque version est un tag et une GitHub Release.

## Organisation du dépôt

| Chemin | Contenu |
|---|---|
| `lab/` | préparation de l'hôte et scripts du laboratoire |
| `docs/` | documentation (6 langues) |
| `tools/` | contrôles du dépôt (confidentialité, documentation) |
| `CHANGELOG/` | journal des modifications (6 langues) |
| `.github/` | formulaires d'issues, guide des issues, workflows |
