[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 07 · Benchmark

> 🚧 Le benchmark IA arrive pendant le développement de la v0.1. Cette page explique les règles.

## Ligues

| Ligue | Compare |
|---|---|
| 🧠 Ligue des modèles (principale) | des modèles avec les mêmes outils et règles |
| 🧑‍💻 Ligue humaine | des humains — la référence qui donne du sens aux scores de l'IA |
| 🛠 Ligue des agents (plus tard) | des produits complets comme les agents de code, connectés via MCP |

Le record du concepteur des scénarios est affiché comme *record de référence*, car il connaît déjà les réponses.

## Top 10 recommandé

- Les dix modèles ayant les **meilleurs scores sur OUTAGE-Bench**.
- Une nouvelle version d'un modèle déjà dans la liste remplace l'ancienne.
- Un nouveau modèle entre s'il se classe dans le top 10 ; le 11e sort. Sinon, son résultat est seulement enregistré.
- Les anciens résultats ne sont jamais supprimés.

## Choisir les modèles

- Cochez des modèles du Top 10 recommandé et ajoutez les vôtres — **jusqu'à 10 par session**.
- Les clés ne sont demandées que pour les fournisseurs choisis, ou une seule clé OpenRouter pour tous.
- Les modèles locaux (Ollama, LM Studio) n'ont pas besoin de clé.
- Le nombre de passages prévu s'affiche avant de commencer.

## Versions figées

- Uniquement des identifiants figés (avec version ou date). Les alias comme `latest` sont remplacés par l'identifiant réel.
- Chaque résultat enregistre : fournisseur, identifiant du modèle, réglages, point d'accès, date, version d'OUTAGE-Bench, pack de scénarios (+empreinte), graine, entreprise, scénario et scores.
- Les scores ne se comparent qu'au sein d'un même pack de scénarios.

## Automatisation des nouveaux modèles

```
détection quotidienne → classement (nouvelle version / nouveau modèle) → pull request
→ approbation du mainteneur → essai (3 scénarios faciles) → passage complet
→ Top 10 mis à jour → version mineure +1 → journal en 6 langues → release → classement
```

## Badges de confiance

| Badge | Signification |
|---|---|
| ✅ Officiel | exécuté par l'automatisation officielle |
| 🔁 Reproduit | résultat communautaire relancé officiellement avec un résultat proche |
| 🟡 Communauté | a passé les contrôles automatiques, pas encore reproduit |
