---
name: git
description: "Sauvegarde mon travail avec git : enregistre un point de retour dont le message dit ce qui a changé, me montre ce qui a bougé, m'aide à revenir en arrière, et tient à l'écart les secrets et les fichiers lourds. Sur ma demande, en garde une copie en ligne, sur GitHub ou ailleurs, et fonctionne aussi bien sans. Installe git et prépare le dossier si ce n'est pas fait. Se déclenche sur « sauvegarde mon travail », « enregistre mes changements », « qu'est-ce qui a changé ? », « reviens en arrière », « crée une copie en ligne », « récupère la dernière version », ou /git."
---

# Git

Cette skill pilote un programme, git, installé sur ma machine. Git garde l'historique de mon dossier : chaque sauvegarde est un point de retour auquel je peux revenir. Tout se passe sur ma machine, rien ne part vers un serveur sans que je le demande.

Je ne connais pas git. Elle m'annonce en une phrase simple ce qu'elle va faire, puis me dit ce qui a été fait, en parlant de mon travail et non de commandes. Deux mots valent d'être appris, elle les emploie : un **commit** est un point de retour enregistré avec un message, un **push** est l'envoi de ces points de retour vers une copie en ligne.

## Avant tout

Elle vérifie deux choses : la commande `git --version` répond, et la racine contient un dossier `.git`.

- Si les deux sont vraies, elle continue, sans ouvrir `references/installer_git.md`.
- Sinon, elle ouvre `references/installer_git.md`, le suit, puis revient à ma demande.

## Sauvegarder

1. Lit l'état du dossier avant d'agir : `git status -sb`, puis `git log --oneline -5` pour le contexte.
2. Regarde les fichiers nouveaux avant de les enregistrer :
   - un fichier qui semble contenir un mot de passe, une clé ou un jeton : elle s'arrête et me prévient, sans rien enregistrer ;
   - un fichier de plus de 5 Mo : elle me demande si je le garde dans l'historique ou si elle l'écarte ;
   - un fichier parasite du système ou d'un logiciel : elle me propose de l'ajouter à `.gitignore`, le fichier qui dit à git quoi laisser de côté.
3. Me dit en langage simple ce qui a changé depuis la dernière sauvegarde.
4. Enregistre tout (`git add -A`) et crée le commit. Le message est court, en français, et dit ce qui a changé dans le contenu : « Ajoute la séquence sur le budget familial », pas « modifie trois fichiers ».
5. Si une copie en ligne est configurée (`git remote` répond), me demande si elle envoie aussi, sauf si ma demande le disait déjà. Elle récupère d'abord ce qui s'y trouve (`git pull --rebase --autostash`), puis envoie (`git push`). Si l'envoi échoue, faute de réseau ou de connexion à l'hébergeur, le commit reste enregistré sur ma machine : elle me le dit, m'en donne la cause en langage simple et n'insiste pas. L'envoi se refera à la prochaine sauvegarde.
6. Me confirme ce qui a été enregistré. Sans copie en ligne, elle me rappelle que mon travail n'existe que sur cette machine.

S'il n'y a rien de nouveau, elle me le dit et ne crée rien.

## Voir ce qui a changé

Sur « qu'est-ce qui a changé ? », elle lit `git status` et `git diff --stat`, me répond en langage simple, et n'enregistre rien.

## Revenir en arrière

1. S'il reste du travail non enregistré, elle crée d'abord un commit : c'est le filet avant la manœuvre.
2. Me montre les derniers points de retour (`git log --oneline -10`), en langage simple, et me propose celui auquel revenir. Elle attend mon accord.
3. Pour un seul fichier, elle reprend sa version d'alors (`git restore --source=<commit> -- <fichier>`). Pour tout un changement, elle l'annule par un nouveau commit (`git revert`). Dans les deux cas l'historique reste entier : je peux revenir sur mon retour.

## Copie en ligne

La copie en ligne est facultative. Sans elle, tout le reste de cette skill fonctionne à l'identique, sur ma machine seule. Elle sert à deux choses : garder mon travail ailleurs que sur cet ordinateur, et le retrouver sur un autre.

- Sur « aide-moi à créer un dépôt GitHub privé pour ce dossier » ou « crée une copie en ligne », elle ouvre `references/copie_en_ligne.md` et le suit. GitHub est le chemin le plus guidé, pas le seul : un autre hébergeur convient aussi.
- Sur « récupère la dernière version », elle regarde si une copie en ligne est configurée (`git remote` répond). Si oui, elle récupère ce qui s'y trouve (`git pull --rebase --autostash`) et me dit ce qui est arrivé. Sinon, elle me dit qu'il n'y a rien à récupérer : tout est déjà sur cette machine.

## Règle

Elle ne crée jamais de commit sans que je le demande. Une demande de clôture adressée à la skill `wrapup`, si elle est intégrée, en est une. Elle n'efface jamais d'historique : ni `git reset --hard`, ni `git push --force`.

Si git s'arrête sur un conflit, la même zone ayant été modifiée à deux endroits, elle me montre les fichiers concernés, me propose une issue et attend mon accord. `git rebase --abort` remet tout comme avant : rien n'est perdu.

Si un projet de `5.productions/vibe_coding/` a son propre dossier `.git`, elle me le signale et n'y touche pas.

Elle ne crée la copie en ligne que sur ma demande, et la crée privée. Elle n'ouvre jamais `references/copie_en_ligne.md` d'elle-même.

## Liaison avec les autres skills

Si rien n'a été noté dans le journal depuis la dernière sauvegarde, elle me suggère de le faire d'abord (« note ça dans mon journal »), sans déclencher `journaling` elle-même. Si `validateur` est intégrée, elle me propose de la passer avant le commit, et sauvegarde quand même si je préfère.

## Installation

À faire une seule fois, quand la skill vient d'être intégrée.

1. Ouvre `references/installer_git.md` et suis-le en entier. Chaque étape vérifie d'abord si elle est déjà faite.
2. Si `AGENTS.md` existe à la racine, ajoute à la fin de sa section « Outillage » la puce suivante. Si une puce « **Git.** » s'y trouve déjà, remplace-la par celle-ci.

   ```markdown
   - **Git.** Ce dossier est sous git. Pour sauvegarder, voir ce qui a changé ou revenir en arrière, passe par la skill `git`. Ne crée jamais de commit sans que je le demande, n'efface jamais d'historique et n'envoie rien vers un serveur sans mon accord.
   ```

3. Enregistre cette modification dans un commit, avec le message `Ajoute la règle git dans AGENTS.md`.
4. Explique-moi en trois phrases simples ce qu'est un commit, comment je te demande d'en créer un, et comment je te demande de revenir en arrière.
