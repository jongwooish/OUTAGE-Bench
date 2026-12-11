[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 08 · Dépannage

Les problèmes rencontrés en construisant OUTAGE-Bench sont rassemblés ici. Des captures d'écran seront ajoutées au fil du projet.

| Symptôme | À vérifier |
|---|---|
| `Could not read the Docker repository` | Si le dépôt officiel Docker fournit Debian 13 (trixie) pour votre architecture. Lancez `sudo apt-get update` et lisez l'erreur complète. |
| Une ligne rouge `[x]` avec des caractères cassés (`♦`) juste après le lancement de `setup-host.sh` | Un ancien paquet refusait de tourner en `root`, et la console texte ne sait pas afficher les caractères non anglais. Utilisez les scripts actuels (ils fonctionnent en `root` ou avec un utilisateur sudo et affichent en anglais). |
| `E: The repository 'cdrom://[Debian GNU/Linux ...]' does not have a Release file.` | Debian a été installé depuis une image DVD/BD et une source `cdrom:` est restée dans `/etc/apt/sources.list`. Le `setup-host.sh` actuel la désactive et ajoute le miroir officiel automatiquement. Pour corriger à la main : commentez la ligne `deb cdrom:`, ajoutez des sources sur une ligne comme `deb http://deb.debian.org/debian trixie main contrib non-free non-free-firmware` s'il n'y en a aucune, puis lancez `apt-get update`. |
| `E: Malformed entry 1 in sources file /etc/apt/sources.list.d/debian.sources (URI)` | Le fichier `.sources` a été saisi ou collé avec une faute de frappe ou des espaces en début de ligne. Supprimez-le et utilisez le format sur une ligne `deb http://...` dans `/etc/apt/sources.list`. Collez les commandes via SSH plutôt que dans la console VMware. |
| `usermod: user '' does not exist` pendant l'installation de containerlab (en `root`) | Sans gravité. Le paquet containerlab essaie d'ajouter l'utilisateur appelant au groupe `clab_admins` ; en `root`, cet utilisateur n'existe pas. `root` peut utiliser containerlab quand même. |
| `./outage: No such file or directory` | Lancez-la depuis le dossier du dépôt (`cd ~/OUTAGE-Bench`) et faites `git pull` pour avoir la dernière version. |
| `RECOVERED` après 0 seconde, ou une correction semble passer avant la vérification | Vous avez collé plusieurs lignes d'un coup. Lancez les commandes une à la fois et attendez la fin de chacune. |
| `bind() to 0.0.0.0:80 failed (98: Address in use)` au démarrage de nginx | nginx tourne déjà. Vérifiez avec `ps` avant de le relancer. |
| `The lab was rebuilt during the game … does not count` | `lab up` ou `lab reset` a été lancé pendant une partie, ce qui annule la panne. Recommencez le scénario. |
| `./outage lab up` se termine par `Health: 3/4` ou moins | Attendez une minute et lancez `./outage check`. Si c'est toujours rouge, lancez `./outage lab reset`. |
| `permission denied ... docker.sock` | Vous ne vous êtes pas reconnecté après `setup-host.sh`. Déconnectez-vous et reconnectez-vous, ou redémarrez. |
| L'image FRR ne se télécharge pas | La VM a besoin d'Internet (NAT). Essayez `ping -c 3 1.1.1.1`, puis `docker pull quay.io/frrouting/frr:10.4.1` et lisez l'erreur. |
| `containerlab: command not found` | Relancez `lab/01-host-setup/setup-host.sh` et vérifiez son résumé. |
| OSPF n'atteint jamais Full | Attendez jusqu'à une minute, puis lancez `sudo docker logs clab-outage-smoke-r1`. |
| `verify.sh` affiche FAIL juste après le déploiement | OSPF a besoin de 10 à 40 secondes. Relancez `verify.sh`. |

## Captures de vrais problèmes

### `./outage: No such file or directory`

La nouvelle version n'était pas encore sur GitHub, donc `git pull` a répondu *Already up to date*. Refaites un pull une fois qu'elle est publiée.

![./outage: No such file or directory](../../assets/screenshots/m1-01-01-pull-not-pushed.png)

### `RECOVERED` après 0 seconde

Plusieurs lignes ont été collées d'un coup : la correction s'est exécutée avant le premier contrôle. Lancez une ligne à la fois.

![RECOVERED` après 0 seconde](../../assets/screenshots/m1-02-07-recovered-0s-error.png)

### `bind() ... failed (98: Address in use)`

nginx a été lancé une seconde fois alors qu'il tournait déjà.

![bind() ... failed (98: Address in use)](../../assets/screenshots/m1-02-03-nginx-address-in-use.png)

Toujours bloqué ? Ouvrez un 🐞 Bug report : [guide des issues](../../../.github/issue-guide/README/README.fr.md)
