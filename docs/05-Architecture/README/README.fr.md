[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 05 · Architecture

> 🚧 Conception prévue pour la v0.1. Les parties marquées *now* existent déjà.

```
outage (CLI / écran web)
 ├─ lobby      crée un laboratoire privé pour chaque session
 ├─ lab        déploie, réinitialise et supprime les topologies containerlab  (now: lab/)
 ├─ engine     scénario → graine → injection → chrono → jugement (bibliothèque standard Python uniquement)
 ├─ checker    collecte l'état avec docker exec et le compare                 (now: verify.sh)
 ├─ recorder   journalise chaque commande, retire noms d'utilisateur, chemins et IP réelles
 ├─ reporter   rédige le post-mortem
 └─ web        choix des modèles, clés, sessions, comparaison, soumission, replays
bench/
 ├─ mcp-server les 4 seuls outils qu'une IA peut utiliser :
 │             run_command, read_ticket, read_alerts, submit_report
 ├─ providers  compatible OpenAI / Anthropic / Gemini, listes de modèles, détection d'IA locale
 ├─ runner     modèles (max 10) × 20 scénarios × graines
 ├─ roster     Top 10 recommandé
 ├─ watch      détecte les nouveaux modèles et versions
 └─ results    résultats JSON (jamais supprimés)
```

## Règles de conception

- **Les réponses restent sur le serveur.** Le détail de la panne, la cause racine et la graine ne sont jamais montrés au joueur, humain ou IA.
- **Chaque session a son propre laboratoire.** Une session ne peut pas en affecter une autre.
- **On peut toujours réinitialiser.** Toute erreur s'annule en réinitialisant le laboratoire.
- **Le moteur n'utilise que la bibliothèque standard Python.** La partie IA (`bench/`) peut utiliser des bibliothèques supplémentaires.

## Éditions (prévues)

| Édition | Contenu |
|---|---|
| Laboratoire | VM Linux + script d'installation (jeu et benchmark) |
| OVA | VM toute prête pour VMware |
| Web | classement et visionneuse de replays dans le navigateur (lecture seule) |
