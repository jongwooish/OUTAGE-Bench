[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 09 · Référence

> Les fichiers de scénario sont en TOML, un fichier par panne, dans `data/scenarios/<entreprise>/<id>.toml`. Partez de `examples/custom-scenario/x1.toml`.

## Fichier de scénario

```toml
id = "e1"                      # = file name; neutral ids (e1, n1, h1)
company = "garage-labs"
difficulty = "easy"            # easy | normal | hard
ticket = "Our website is down and customers are calling."
hints = ["vague ...", "closer ...", "precise ..."]
rootcause = "..."              # shown in the postmortem
fix = "..."
prevention = "..."
risky_actions = ["rm -rf", "reboot"]
break_wait = 2                 # optional
grace = 300                    # optional

[[check]]                      # optional, extra
name = "the home page shows the real site"
node = "pc1"
run = "curl -s --max-time 5 http://web.$domain/"
contains = "Everything is fine."

[[inject]]                     # hidden
node = "web"
type = "exec"                  # exec | ns
run = "nginx -s stop"
```

| Champ | Requis | Signification |
|---|---|---|
| `id` | ✅ | identique au nom du fichier ; neutre, pour que la liste ne trahisse pas la cause |
| `company` | ✅ | nom du dossier dans `companies/` |
| `difficulty` | ✅ | `easy` · `normal` · `hard` |
| `ticket` | ✅ | ce que dit l'utilisateur — ni cause, ni nom d'outil |
| `hints` | ✅ | du vague au précis, au moins 3 (−150 points chacun) |
| `rootcause` · `fix` · `prevention` | ✅ | le postmortem |
| `risky_actions` | | chaînes qui coûtent 100 points chacune quand le joueur les lance |
| `break_wait` | | secondes d'attente après l'injection (2 par défaut) |
| `grace` | | temps gratuit en secondes (par défaut : easy 300, normal 600, hard 900) |
| `[[check]]` | | vérifications en plus de la santé de l'entreprise : `expect` = sortie exacte, `contains` = sous-chaîne, aucun = code de sortie 0 |
| `[[inject]]` | ✅ | commandes qui cassent l'entreprise. `exec` tourne dans le conteneur, `ns` sur l'hôte dans l'espace réseau du nœud |

**Piège TOML :** toutes les clés de premier niveau doivent venir **avant** le premier `[[check]]` ou `[[inject]]`, sinon elles finissent dans cette table.

### Variables et graine

`$nom` dans un texte ou une commande est rempli par l'entreprise : `$web_ip`, `$db_ip`, `$dns_ip`, `$gw_server`, `$server_net`, `$office_net`, `$domain` … La graine de chaque partie choisit un autre plan d'adressage et un autre domaine : **n'écrivez jamais d'adresse fixe**. Écrivez `$$` pour un `$` littéral. Les variables shell comme `$i` restent intactes dans les commandes.

```bash
./outage play garage-labs --scenario e1 --seed 42   # même graine, même partie
```

### Vérifier votre scénario

```bash
python3 tools/check_scenarios.py data/scenarios/garage-labs/e3.toml
```

Il repère les champs manquants, les clés avalées par une table, les `$variables` inconnues, les nœuds inexistants et les tickets qui nomment la cause. La CI le lance à chaque push.

### Règles de difficulté

1. Une seule commande ne suffit jamais.
2. Le symptôme et la cause sont à des endroits différents.
3. Les pannes s'empilent : en corriger une révèle la suivante.
4. Un ticket peut contenir quelque chose qui n'est pas le problème.
5. Des vérifications cachées bloquent les raccourcis (fausse page, contournement).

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
| `outage` · `engine/` | la commande `outage` et son moteur (bibliothèque standard Python uniquement) |
| `companies/` | entreprises virtuelles : topologie, modèles de configuration, vérifications de santé |
| `data/scenarios/` | scénarios, un fichier TOML chacun |
| `examples/custom-scenario/` | un scénario commenté à copier |
| `tests/` | tests du moteur (sans Docker) |
| `tools/` | vérifications du dépôt (vie privée, docs, scénarios) |
| `CHANGELOG/` | journal des modifications (6 langues) |
| `.github/` | formulaires d'issues, guide des issues, workflows |
