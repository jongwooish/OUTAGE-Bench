[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# Journal des modifications

Les changements notables sont consignés ici. Les versions sont publiées sous forme de GitHub Releases.

## [Non publié]

### Ajouté
- Squelette du dépôt : README, documentation en 6 langues, formulaires d'issues, guide des issues.
- `lab/01-host-setup` : préparation de l'hôte Debian 13 (Docker Engine, containerlab, image FRR).
- `lab/02-smoke-test` : deux routeurs FRR reliés en OSPF et un contrôle automatique (`verify.sh`).
- `lab/03-first-outage` : la première panne d'entraînement avec ticket, indices et réponse.
- CI : contrôle de confidentialité (secrets, jetons, chemins propres à une machine), shellcheck, YAML, règles de documentation.
- Commande `outage` et moteur : construire une entreprise virtuelle, injecter une panne, vérifier, indices, score, postmortem.
- Garage Labs (routeur, switch, web, DNS, base de données, PC de bureau) avec cinq scénarios difficiles (2 easy, 2 normal, 1 hard).
- Plans d'adressage et domaines tirés d'une graine, temps gratuit par difficulté, vérifications de scénario cachées.
- Enregistreur de commandes (`outage shell`, `outage run`) et −100 points par commande risquée.
- `tools/check_scenarios.py` et `examples/custom-scenario`.
- Benchmark IA : quatre outils, boucle d'agent, connexions compatibles OpenAI / Anthropic / Gemini, assistant de modèles, détection d'IA locale, `bench --pick` (jusqu'à 10), résultats JSON, serveur MCP.
- Classement : un format de résultat unique, `outage submit`, bot de soumission (issue → pull request vérifiée), classement GitHub Pages en 6 langues avec relecture, `outage web`.
- Docs : `10 · Pas à pas` — d'un PC vide au classement avec VMware, lentement ; README réorganisé (sommaire, composants principaux, structure du projet, contribuer, citation).
- Nightshift Corp. : un siège avec VLAN et une agence reliée par une ligne privée (OSPF, liaison FAI), 8 nœuds, 5 scénarios. Descriptions des nœuds pour les joueurs et les agents (`nodes.toml`).
