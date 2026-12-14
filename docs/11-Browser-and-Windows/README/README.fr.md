[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 11 · Éditions navigateur et Windows

OUTAGE-Bench casse de vrais serveurs Linux, donc une machine Linux tourne toujours quelque part. Ces deux éditions la placent là où c'est le plus simple pour vous :

| Édition | Où tourne Linux | Il faut | Idéal pour |
|---|---|---|---|
| 🌐 **Navigateur** (GitHub Codespaces) | une machine cloud de GitHub | un compte GitHub et un navigateur | essayer en 5 minutes, sur n'importe quel ordinateur |
| 🪟 **Application Windows** | WSL 2 sur votre PC | Windows 10/11, virtualisation activée, droits administrateur une fois | jouer hors ligne sur votre PC |
| 🖥 VMware (la méthode classique) | une VM sur votre PC | voir [10 · Pas à pas](../../10-Step-by-Step/README/README.fr.md) | contrôle total, instantanés |

Les parties, les scores et le classement sont les mêmes dans toutes les éditions.

---

## 🌐 Édition navigateur (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/jongwooish/OUTAGE-Bench?quickstart=1)

1. Cliquez sur le bouton ci-dessus (ou dans le README) et connectez-vous à GitHub.
2. Gardez la machine proposée (4 cœurs) et cliquez sur **Create codespace**. Le premier démarrage prend quelques minutes ; VS Code s'ouvre dans votre navigateur.
3. Le terminal en bas affiche un court accueil. Lancez une ligne à la fois :

```bash
./outage lab up garage-labs
```

```bash
./outage play garage-labs --level easy
```

4. **Écran web :** lancez `./outage web --host 0.0.0.0`, ouvrez l'onglet **PORTS**, cliquez sur le globe à côté du port **8765**, et ajoutez à l'adresse la partie `?token=...` affichée dans le terminal.

**Coût.** Codespaces est facturé à *votre* compte GitHub, pas à ce projet. Les comptes personnels ont un quota mensuel gratuit d'heures de cœur et de stockage ; une fois épuisé, les codespaces s'arrêtent jusqu'au mois suivant, sauf si vous avez fixé une limite de dépenses. Arrêtez le codespace pendant vos pauses (*Codespaces → … → Stop*) : une machine à 4 cœurs consomme 4 heures de cœur par heure.

**Limites.** Codespaces n'a pas de virtualisation imbriquée ; OUTAGE-Bench n'en a pas besoin. Si une entreprise avec des VLAN (Nightshift Corp., Maple High) ne démarre pas en bonne santé dans un codespace, le noyau de la machine cloud n'a peut-être pas un module : utilisez l'application Windows ou VMware pour celles-ci.

---

## 🪟 Application Windows

L'application est un petit lanceur. Elle prépare WSL 2 (Linux dans Windows), y installe Debian, Docker et containerlab, puis ouvre l'écran web dans votre navigateur. La relancer ne fait que ce qui manque encore.

1. Téléchargez **OUTAGE-Bench.exe** depuis la dernière [Release](https://github.com/jongwooish/OUTAGE-Bench/releases). (Vous préférez un script ? `OUTAGE-Bench.ps1` est joint aussi : c'est le même code.)
2. Vérifiez le téléchargement avec `SHA256SUMS.txt` de la même release (PowerShell : `Get-FileHash .\OUTAGE-Bench.exe`).
3. **La première fois seulement :** clic droit → **Exécuter en tant qu'administrateur**. Si WSL manque, il est installé et Windows demande un redémarrage. Après le redémarrage, relancez l'application (un double-clic normal suffit ensuite).
4. Attendez l'installation de Debian, Docker et containerlab (5 à 10 minutes la première fois).
5. Votre navigateur ouvre `http://localhost:8765/?token=...` : l'écran web. Gardez la fenêtre de l'application ouverte pendant que vous jouez ; fermez-la pour arrêter.

**Windows SmartScreen** peut avertir car l'application n'est pas signée. Cliquez sur *Informations complémentaires → Exécuter quand même* seulement si la somme de contrôle correspond à la release.

**La ligne de commande au lieu de l'écran web :**

```powershell
.\OUTAGE-Bench.exe -Shell
```

ouvre un shell Linux dans OUTAGE-Bench, où toutes les commandes `./outage` des autres guides fonctionnent.

**Avant de commencer :**

| Vérification | Comment |
|---|---|
| La virtualisation est activée | Gestionnaire des tâches → Performance → Processeur → *Virtualisation : Activé* |
| Mémoire | 16 Go de RAM recommandés (WSL prend ce dont les labos ont besoin) |
| Disque | environ 20 Go libres |

**En cas de problème**

| Ce que vous voyez | Que faire |
|---|---|
| "WSL is not installed yet ... Run as administrator" | Lancez l'application une fois en administrateur, puis redémarrez Windows. |
| "Could not install Debian" | Activez la virtualisation dans le BIOS/UEFI ; redémarrez et réessayez. |
| A step failed inside Linux | Lancez `OUTAGE-Bench.exe -Shell` et lisez le message ; [08 Dépannage](../../08-Troubleshooting/README/README.fr.md) couvre la partie Linux. |
| Le navigateur n'affiche rien | Attendez quelques secondes et rechargez ; l'adresse doit contenir `?token=`. |

---

## ✅ Runs officiels (mainteneurs)

Le workflow **official-bench** (onglet Actions → *official-bench* → *Run workflow*) fait jouer des modèles d'IA sur un runner hébergé par GitHub et ouvre une pull request avec les résultats dans `data/results/official/` (✅ sur le classement).

- Modèles gratuits : GitHub Models via le jeton propre au workflow. La liste est dans [`bench/official.toml`](../../../bench/official.toml) et est vérifiée contre le catalogue réel au lancement.
- Les modèles payants de [`bench/roster.toml`](../../../bench/roster.toml) participent seulement si leur clé est définie comme secret Actions (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, ...). Les clés n'entrent jamais dans le dépôt.
- Il tourne aussi une fois par mois sur Garage Labs avec les modèles gratuits. Les transcriptions sont jointes à chaque run pendant 30 jours.

Plus : [07 Benchmark](../../07-Bench/README/README.fr.md) · [10 · Pas à pas](../../10-Step-by-Step/README/README.fr.md)
