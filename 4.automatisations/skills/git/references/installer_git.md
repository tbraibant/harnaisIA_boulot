# Installer git et préparer le dossier

À ouvrir seulement si `git --version` ne répond pas, ou si la racine n'a pas de dossier `.git`. Tous les chemins sont relatifs à la racine.

Avance une étape à la fois. Explique-moi en une ou deux phrases simples ce que tu vas faire avant chaque commande, et attends mon accord avant toute installation. À chaque étape, vérifie d'abord si elle est déjà faite, et passe à la suivante si c'est le cas.

## Étape 1. Vérifier que git est installé

Lance `git --version`. Si git répond, passe à l'étape 2.

Sinon, dis-moi quel système j'utilise et propose-moi l'installation qui lui correspond, sans rien lancer avant mon accord :

- Mac : `xcode-select --install`. Une fenêtre s'ouvre et télécharge les outils de développement d'Apple, ce qui peut prendre une dizaine de minutes.
- Windows : `winget install --id Git.Git -e --source winget`. Si `winget` ne répond pas, donne-moi le lien https://git-scm.com/downloads/win pour que j'installe git moi-même.
- Linux : le gestionnaire de paquets de ma distribution (par exemple `sudo apt install git`).

Après l'installation, relance `git --version`. Si la commande ne répond toujours pas, dis-moi de fermer puis rouvrir mon terminal et de te redemander « sauvegarde mon travail », et arrête-toi là.

## Étape 2. Créer le dépôt

Vérifie si la racine est déjà un dépôt git (présence d'un dossier `.git` à la racine). Si oui, passe à l'étape 3.

Si la racine se trouve à l'intérieur d'un autre dépôt git (un dossier parent contient un `.git`), ne crée rien : explique-moi la situation et arrête-toi là.

Sinon, crée le dépôt à la racine avec `git init`, et nomme la branche principale `main`.

## Étape 3. Dire à git qui je suis

Lance `git config user.name` et `git config user.email`. Si les deux répondent, passe à l'étape 4.

Sinon, demande-moi le nom et l'adresse électronique à inscrire dans l'historique, puis enregistre-les pour ce dossier seulement (`git config user.name "..."` et `git config user.email "..."`, sans l'option `--global`). Ne les invente jamais.

## Étape 4. Écarter ce qui ne doit pas être enregistré

Crée à la racine le fichier `.gitignore` suivant. S'il existe déjà, ajoute seulement les lignes qui manquent.

```gitignore
# Fichiers parasites du système
.DS_Store
Thumbs.db

# Fichiers temporaires du dépôt
1.depot/tmp/

# Secrets : mots de passe, clés, jetons
.env
*.key
*.pem
```

Git n'enregistre pas les dossiers vides. Pour que mon architecture soit conservée en entier, dépose un fichier vide nommé `.gitkeep` dans chaque dossier vide du projet, sauf dans `1.depot/tmp/`.

## Étape 5. Premier point de retour

S'il existe déjà des commits, passe cette étape.

Lance `git status` et montre-moi, en langage simple, la liste des fichiers qui vont être enregistrés. Signale-moi tout fichier de plus de 5 Mo et tout fichier qui semble contenir un mot de passe, une clé ou un jeton. Attends mon accord.

Une fois mon accord donné, enregistre tout (`git add -A`) puis crée le premier commit avec le message `Premier point de retour : harnais monté`.

## Pour finir

Dis-moi que mon travail n'existe pour l'instant que sur cette machine. La copie en ligne est une étape suivante, facultative, que je pourrai te demander par « aide-moi à créer un dépôt GitHub privé pour ce dossier ». Ne la lance pas maintenant.
