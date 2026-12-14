[English](../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md)

# 03 · Guide des scénarios

> 🚧 Les scénarios sont en cours d'écriture pour la v0.1. Seuls les tickets sont listés ici — les causes restent cachées pour que le défi reste équitable.

Chaque entreprise a cinq scénarios : 🟢 2 faciles, 🟡 2 normaux, 🔴 1 difficile.

> Les scénarios sont volontairement difficiles : une seule commande ne suffit jamais, le symptôme et la cause sont à des endroits différents, les pannes s'empilent et les tickets peuvent contenir des éléments qui ne sont pas le problème.

## 🏠 Garage Labs
| | Ticket |
|---|---|
| 🟢 e1 | "Our website is down and customers are calling. It worked an hour ago." (Le site est en panne et les clients appellent. Il marchait il y a une heure.) |
| 🟡 n1 | "Since this morning nobody in the office can open our website. …" (Depuis ce matin, personne au bureau ne peut ouvrir le site. Les développeurs n'ont rien changé et tout marche depuis la salle serveurs.) |
| 🔴 h1 | "After last night's maintenance everything is weird. …" (Depuis la maintenance d'hier soir, tout est bizarre. La page de la galerie photo ne finit jamais de charger …) |
| 🟢 e2 | "Since this morning's deploy every visitor gets a 'Forbidden' page instead of our website. …" (Depuis le déploiement de ce matin, chaque visiteur voit une page 'Forbidden' au lieu du site. Le développeur jure n'avoir envoyé que la nouvelle page d'accueil.) |
| 🟡 n2 | "Yesterday the network team swapped some hardware in the server room. Now the website doesn't work from the office PC. …" (Hier, l'équipe réseau a remplacé du matériel en salle serveurs. Depuis, le site ne marche plus depuis le PC du bureau. L'équipe dit avoir vérifié le DNS deux fois.) |

## 🏢 Nightshift Corp.
| | Ticket |
|---|---|
| 🟢 e1 | « Depuis le déménagement des bureaux hier soir, le PC de l'accueil au siège n'ouvre plus rien … » |
| 🟢 e2 | « Personne n'arrive à ouvrir l'intranet, ni au siège ni à l'agence. … » |
| 🟡 n1 | « Depuis hier soir, l'agence n'atteint plus rien au siège … » |
| 🟡 n2 | « Plus personne dans l'entreprise n'a Internet depuis que le fournisseur a changé notre modem ce matin. … » |
| 🔴 h1 | « Depuis la mise à niveau de la ligne vers l'agence, la connexion de l'agence n'arrête pas de tomber et revenir. … » |

**Construit et en bonne santé :**

![Nightshift Corp.](../../assets/screenshots/m5-01-01-nightshift-lab-up.png)

<details>
<summary>Ce que `./outage check` affiche au début de chaque scénario (un léger indice)</summary>

**e1**

![e1 check](../../assets/screenshots/m5-02-01-nightshift-e1-check.png)

**e2**

![e2 check](../../assets/screenshots/m5-02-02-nightshift-e2-ticket-check.png)

**n1**

![n1 check](../../assets/screenshots/m5-02-03-nightshift-n1-check.png)

**n2**

![n2 check](../../assets/screenshots/m5-02-04-nightshift-n2-check.png)

**h1**

![h1 check](../../assets/screenshots/m5-02-05-nightshift-h1-check.png)

</details>

## 🏫 Maple High
| | Ticket |
|---|---|
| 🟢 e1 | « Les portables allumés ce matin dans la salle informatique du 3e étage n'ont pas Internet … » |
| 🟢 e2 | « Tout le 3e étage est coupé : ni portail, ni Internet, les enseignants ne peuvent pas se connecter. … » |
| 🟡 n1 | « Depuis le déménagement des serveurs ce week-end, aucun enseignant ne peut se connecter au carnet de notes. … » |
| 🟡 n2 | « Toute l'école est extrêmement lente aujourd'hui. … » |
| 🔴 h1 | « Les cours en ligne du 3e étage n'arrêtent pas de se figer. … » |

**Construit et en bonne santé :**

![Maple High](../../assets/screenshots/m5-03-01-maple-high-lab-up.png)

<details>
<summary>Ce que `./outage check` affiche au début de chaque scénario (un léger indice)</summary>

**e1**

![e1 check](../../assets/screenshots/m5-03-02-maple-e1-check.png)

**e2**

![e2 check](../../assets/screenshots/m5-03-03-maple-e2-check.png)

**n1**

![n1 check](../../assets/screenshots/m5-03-04-maple-n1-check.png)

**n2**

![n2 check](../../assets/screenshots/m5-03-05-maple-n2-check.png)

**h1**

![h1 check](../../assets/screenshots/m5-03-06-maple-h1-check.png)

</details>

## 🖥 CloudNine Hosting
| | Ticket |
|---|---|
| 🟢 e1 | « Depuis que l'équipe réseau a nettoyé les anciennes règles d'accès hier soir, les clients voient une erreur de base de données sur chaque page … » |
| 🟢 e2 | « Chaque page de la boutique affiche une page d'erreur 502 depuis la mise à jour du répartiteur ce matin. … » |
| 🟡 n1 | « Environ un rafraîchissement sur deux de la boutique échoue … » |
| 🟡 n2 | « edge1 est en maintenance planifiée depuis 09:00 … depuis, toute la boutique est hors ligne pour les clients. … » |
| 🔴 h1 | « Ça a commencé par des erreurs de base de données, puis le serveur 1 a cessé de répondre, et maintenant plus rien ne marche. … » |

## Parties fixes et parties aléatoires

| Partie | Fixe ou aléatoire |
|---|---|
| Structure de l'entreprise | fixe |
| Type de panne | fixe |
| Plages IP, noms d'hôtes, emplacement de la panne | aléatoire (selon la graine) |
