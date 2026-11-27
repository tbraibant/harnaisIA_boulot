# Créer la copie en ligne

À ouvrir seulement quand je demande une copie en ligne de mon dossier. Tous les chemins sont relatifs à la racine.

Avance une étape à la fois. Explique-moi en une ou deux phrases simples ce que tu vas faire avant chaque commande, et attends mon accord avant toute installation et avant tout envoi. À chaque étape, vérifie d'abord si elle est déjà faite, et passe à la suivante si c'est le cas.

Rien ici n'est obligatoire. Si je renonce en cours de route, ou si une étape échoue, dis-moi que la sauvegarde sur ma machine continue de fonctionner comme avant, et arrête-toi là.

## Étape 1. Vérifier le point de départ

Lance `git remote -v`. Si une adresse répond, la copie en ligne existe déjà : montre-moi cette adresse et arrête-toi là.

Lance `git log --oneline -1`. S'il n'y a encore aucun commit, suis d'abord la section « Sauvegarder » de `SKILL.md`, puis reviens ici.

Regarde ensuite ce qui partirait en ligne (`git ls-files`) et signale-moi :

- tout fichier qui semble contenir un mot de passe, une clé ou un jeton ;
- tout fichier qui semble contenir des données sur des personnes : noms d'élèves, notes, coordonnées ;
- tout fichier de plus de 50 Mo, GitHub refusant ceux de plus de 100 Mo.

Rappelle-moi qu'un dépôt privé n'est visible que de moi, mais reste hébergé chez un tiers. Attends mon accord avant de continuer.

## Étape 2. Choisir où

Demande-moi où je veux cette copie, et suis ma réponse :

- j'ai un compte GitHub : passe à l'étape 3 ;
- je n'en ai pas et j'en veux un : donne-moi le lien https://github.com/signup. Je crée le compte moi-même dans mon navigateur, puis je te le dis, et tu passes à l'étape 3 ;
- je préfère un autre hébergeur (GitLab, Codeberg, la forge de mon école), ou j'ai déjà créé un dépôt vide quelque part : passe à l'étape 5 ;
- je ne veux aucun compte : arrête-toi là. Dis-moi que copier de temps en temps mon dossier entier sur un disque externe emporte aussi son historique.

Ne me demande jamais un mot de passe dans la conversation.

## Étape 3. Installer l'outil de GitHub et me connecter

Lance `gh --version`. Si la commande ne répond pas, propose-moi l'installation qui correspond à mon système, sans rien lancer avant mon accord :

- Mac : `brew install gh`. Si `brew` ne répond pas, donne-moi le lien https://cli.github.com/ pour que j'installe l'outil moi-même.
- Windows : `winget install --id GitHub.cli`, ou `scoop install gh` si Scoop est installé.
- Linux : le gestionnaire de paquets de ma distribution.

Si je ne veux rien installer, passe à l'étape 5.

Lance ensuite `gh auth status`. Si je suis déjà connecté, passe à l'étape 4.

Sinon, la connexion se fait dans mon navigateur et c'est à moi de la mener. Demande-moi de taper moi-même dans le terminal :

```
gh auth login --hostname github.com --git-protocol https --web
```

Le terminal affiche un code à usage unique, puis ouvre une page de GitHub où je le recopie. Quand je te dis que c'est fait, relance `gh auth status` pour le vérifier.

## Étape 4. Créer le dépôt privé et envoyer

Propose-moi un nom pour le dépôt : celui de mon dossier, en minuscules, sans espace ni accent. Attends mon accord, puis lance :

```
gh repo create <nom> --private --source=. --remote=origin --push
```

Si ce nom est déjà pris sur mon compte, propose-m'en un autre. Passe ensuite à « Pour finir ».

## Étape 5. Sans l'outil de GitHub, ou chez un autre hébergeur

Je crée moi-même, sur le site de l'hébergeur, un dépôt privé et vide : sans fichier README, sans licence, sans `.gitignore`, un dépôt déjà rempli refusant le premier envoi. Sur GitHub, la page est https://github.com/new.

Je te donne l'adresse du dépôt, celle qui commence par `https://` et finit par `.git`. Relie alors mon dossier à cette adresse, puis envoie :

```
git remote add origin <adresse>
git push -u origin HEAD
```

Si l'envoi est refusé parce que je ne suis pas identifié :

- sur GitHub, le mot de passe de mon compte n'est pas accepté à cet endroit. Propose-moi de revenir à l'étape 3, qui règle la connexion ;
- chez un autre hébergeur, renvoie-moi à sa page d'aide sur la connexion par git.

Si je n'arrive pas à me connecter, retire l'adresse (`git remote remove origin`) pour remettre mon dossier dans son état de départ, et dis-le-moi.

## Pour finir

Lance `git status -sb` et vérifie que ma branche suit bien la copie en ligne. Donne-moi ensuite l'adresse du dépôt, et dis-moi trois choses :

- le dépôt est privé ;
- rien ne part tout seul : à chaque sauvegarde, tu me demanderas si tu envoies aussi ;
- pour retrouver mon dossier sur un autre ordinateur, j'y installe git, je te demande de le récupérer depuis cette adresse (`git clone <adresse>`), puis je commence chaque séance par « récupère la dernière version ».
