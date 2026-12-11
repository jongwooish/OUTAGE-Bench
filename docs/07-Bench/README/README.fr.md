[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 07 · Benchmark

> Le benchmark IA fonctionne : ajoutez un modèle, choisissez-en jusqu'à 10 et laissez-les résoudre les mêmes pannes que les humains.

## Démarrage rapide

```bash
./outage model add                       # wizard: provider, key, model
./outage model list                      # recommended, yours, local
./outage bench --pick                    # tick up to 10 models
./outage bench --model "Claude Opus 5.5" --scenario e1 --seeds 1,2,3
./outage mcp                             # for agents that speak MCP
```

**IA locale (sans clé) :** lancez Ollama ou LM Studio sur la même machine — ses modèles apparaissent tout seuls dans la liste.

## Les quatre outils

Un modèle reçoit exactement quatre outils, rien d'autre — ni shell de l'hôte, ni internet :

| Outil | Ce qu'il fait |
|---|---|
| `read_ticket` | le ticket, l'entreprise et ses nœuds |
| `read_alerts` | les vérifications de santé en échec ; s'il n'y en a plus, la panne est réparée et le chrono s'arrête |
| `run_command` | une commande shell sur un nœud (enregistrée ; les commandes risquées coûtent des points) |
| `submit_report` | cause et correction ; termine la partie |

Humains, modèles par API et agents MCP jouent avec les mêmes règles, le même enregistreur et le même score.

## Limites et résultats

- Par partie : 60 appels d'outils et 30 minutes (`--max-steps`, `--max-minutes`), 60 secondes par commande.
- Un résultat JSON par partie dans `.outage/bench/results/`, la transcription complète dans `.outage/bench/logs/`. Ils restent sur votre machine tant que vous ne les soumettez pas.
- Un résultat enregistre l'ID du modèle, le point d'accès, les réglages, la graine, l'empreinte du pack de scénarios, réparé ou non, le temps, les points, les étapes, les commandes risquées et les jetons.
- Les clés sont lues dans les variables d'environnement (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` …). Une clé collée dans l'assistant est gardée dans `~/.config/outage-bench/secrets.json`, lisible par vous seul — jamais dans le dépôt.

## Agents MCP

```bash
./outage play garage-labs --level hard    # lancer une partie
./outage mcp                              # connectez votre agent à cette commande (stdio)
```

Ou laissez le serveur lancer la partie : `./outage mcp --play garage-labs --level hard`.

## Soumettre des résultats et le classement

Chaque partie terminée — la vôtre ou celle d'un modèle — reste sur votre PC dans `.outage/results/`. Rien n'est envoyé tant que vous ne le décidez pas.

1. `./outage submit` (ou le bouton **Créer une soumission** de `./outage web`) vérifie chaque résultat et les regroupe en un seul texte.
2. Ouvrez le formulaire d'issue **📊 Result submission** sur GitHub et collez tout le texte.
3. Un bot revérifie tout et ouvre une pull request. Le mainteneur la fusionne.
4. Le classement se met à jour tout seul : **[https://jongwooish.github.io/OUTAGE-Bench/](https://jongwooish.github.io/OUTAGE-Bench/)** (avec la relecture de chaque commande)

Chaque résultat est revérifié avant d'être accepté : le score est recalculé à partir de ses propres chiffres, les commandes risquées sont recomptées depuis les commandes enregistrées, le pack de scénarios doit correspondre, et les clés, jetons, chemins personnels ou IP publiques sont refusés. Votre nom d'utilisateur GitHub est affiché comme auteur ; dans la ligue humaine, c'est votre nom.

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
