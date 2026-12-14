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

## Problèmes rencontrés en construisant les scénarios

> ⚠️ Ces cas montrent les réponses de scénarios de Garage Labs. Ouvrez-les seulement après avoir joué - ou si vous tombez sur le même problème dans votre propre scénario.

<details>
<summary><b>Spoiler:</b> La bonne correction ne marchait pas : MTU 9500 par défaut dans containerlab (Garage Labs h1)</summary>

La réponse (`ip link set eth2 mtu 1500`) était appliquée, mais le contrôle restait à 4/5. containerlab crée les liens avec une MTU de **9500** par défaut : un port à 1500 entouré de ports à 9500 jetait encore les grandes trames.

![stuck at 4/5](../../assets/screenshots/m1-02-05-h1-not-recovered-error.png)

![eth1/3/4 MTU 9500](../../assets/screenshots/m1-02-06-h1-mtu-9500-cause.png)

Chaque lien de chaque topologie fixe désormais `mtu: 1500`. Faites de même si vous créez votre propre entreprise.

</details>

<details>
<summary><b>Spoiler:</b> Récupéré trop tôt : un chemin qui contournait le labo par le réseau de gestion (Garage Labs n2)</summary>

Le jeu affichait RECOVERED avant la vraie correction. Les conteneurs avaient aussi une interface de gestion (eth0) créée par containerlab, et le trafic contournait simplement le chemin cassé par là.

![3/4 before the fix](../../assets/screenshots/m2-01-04-n2-check-3of4-error.png)

![recovered too early](../../assets/screenshots/m2-01-05-n2-recovered-too-early-error.png)

![traffic left through eth0](../../assets/screenshots/m2-01-06-n2-curl-via-mgmt-cause.png)

![isolated lab, 4/4](../../assets/screenshots/m2-01-08-lab-up-isolated-4of4.png)

La vraie correction ensuite, étape par étape :

![n2-check-2of4](../../assets/screenshots/m2-01-09-n2-check-2of4.png)

![n2-arp-permanent](../../assets/screenshots/m2-01-07-n2-arp-permanent.png)

![n2-arp-fixed-3of4](../../assets/screenshots/m2-01-10-n2-arp-fixed-3of4.png)

![n2-recovered](../../assets/screenshots/m2-01-11-n2-recovered.png)

L'eth0 de chaque nœud est maintenant coupée après la construction : les nœuds ne communiquent que par le réseau de l'entreprise. La dernière image montre le labo isolé, toujours sain.

</details>

<details>
<summary><b>Spoiler:</b> J'ai corrigé le fichier, mais le contrôle reste rouge (Garage Labs e2)</summary>

Un fichier de configuration était corrigé, mais rien ne changeait. Les services lisent leurs fichiers au démarrage ou au rechargement : un fichier modifié ne fait rien avant cela.

![3/5 at the start](../../assets/screenshots/m2-01-01-e2-check-3of5.png)

![file edited, still 3/5](../../assets/screenshots/m2-01-02-e2-file-only-still-3of5.png)

![recovered after the reload](../../assets/screenshots/m2-01-03-e2-recovered.png)

La même leçon dans Garage Labs n1, et le post-mortem écrit par l'enregistreur :

![n1: rndc reload, recovered](../../assets/screenshots/m1-02-04-n1-verified.png)

![postmortem](../../assets/screenshots/m2-02-01-e2-seed7-report-recorder.png)

Après une modification, rechargez ou redémarrez le service (`rndc reload`, `nginx -s reload`, `maple-dhcpd restart` …) puis relancez `./outage check`.

</details>

<details>
<summary><b>Spoiler:</b> Écrans complets des deux problèmes ci-dessus</summary>

Les écrans complets de la récupération en 0 seconde et de l'erreur nginx, avec les commandes lancées.

![0-second recovery, full screen](../../assets/screenshots/m1-02-07-h1-zero-seconds-error.png)

![nginx Address in use, full screen](../../assets/screenshots/m1-02-03-e1-not-broken-error.png)

</details>

Toujours bloqué ? Ouvrez un 🐞 Bug report : [guide des issues](../../../.github/issue-guide/README/README.fr.md)
