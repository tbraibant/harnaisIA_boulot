# La convention contrôlée par le validateur

Ce document décrit, fidèlement à la logique de `scripts/validateur.py`, ce que le validateur tient pour conforme ou en violation. Le contrôle est déterministe : pas de jugement, pas d'exception au cas par cas. Les règles ci-dessous sont exactement celles que le programme applique.

## 1. Nommage des fichiers et des dossiers

### Forme attendue

Un nom de dossier, ou le radical d'un fichier `.md` (son nom sans l'extension), est une suite de **segments séparés par des underscores `_`**, avec un préfixe numéroté facultatif en tête, `N.` (les six dossiers de l'architecture : `1.depot`, `4.automatisations`). Chaque segment est, au choix :

- **tout en minuscules** : `[a-z0-9]+` (`notes`, `methode`, `3e`) ;
- **un acronyme tout en capitales** : `[A-Z][A-Z0-9]*` (`IA`, `RGPD`, `TICE`) ;
- **un numéro à sous-niveau pointé** : `\d+(\.\d+)+` (`1.1`, `2.10`), pour une numérotation du type `module_1.1_titre`.

Motif complet : `^(?:\d+\.)?SEG(?:_SEG)*$`, où `SEG = (?:[a-z0-9]+|[A-Z][A-Z0-9]*|\d+(?:\.\d+)+)`.

Exemples conformes : `evaluation_formative`, `fiche_IA`, `1.depot`, `module_2.10_budget_familial`.

**Interdits** : l'espace, le tiret `-`, l'accent ou tout caractère non-ASCII, le point hors préfixe numéroté ou sous-niveau, et la **casse mixte dans un segment** (`fiche_Ia` : un acronyme s'écrit entièrement en capitales).

### Les raisons de violation

Quand un nom échoue, le rapport liste les problèmes détectés parmi : `espace`, `tiret`, `point hors préfixe numéroté / sous-niveau`, `accent ou caractère non-ASCII`, `casse mixte (acronyme attendu tout en MAJUSCULES)` ou, à défaut, `caractère invalide`. Il ajoute toujours un rappel de la forme attendue, avec une **suggestion** : le nom corrigé (minuscules, accents retirés, tirets, espaces et caractères spéciaux remplacés par des underscores, préfixe numéroté `N.` préservé, underscores de bord supprimés). Les acronymes sont mis en minuscules dans la suggestion : à remettre en capitales à la main si besoin (`fiche_IA`). Un nom qui se viderait entièrement devient `nom_valide`.

### Exception 1 : le préfixe `_`

Un nom qui commence par `_` est admis s'il respecte le reste de la règle. C'est la marque des dossiers et fichiers de service, hors du rangement ordinaire : `_sources/`, `_modele/`, `_brouillon.md`. Après le `_`, les mêmes règles de segment s'appliquent.

### Exception 2 : les fichiers en capitales

Un fichier dont le nom suit `^[A-Z][A-Z0-9_]*\.md$` est **exempté du contrôle de nommage**. Ce sont les fichiers structurants : `AGENTS.md`, `CLAUDE.md`, `JOURNAL.md`, `IDENTITE.md`, `PERSONA.md`, `SKILL.md`, et ceux qu'une skill crée sur ce modèle (`IDEA.md`, `PLAN.md`). L'exemption ne porte **que sur le nom** : leur en-tête et leurs dates restent vérifiés comme pour n'importe quel `.md`.

### Exception 3 : les noms-dates (fichiers seulement)

Un fichier dont le radical est une **date ISO 8601** est admis malgré ses tirets : `^\d{4}-\d{2}-\d{2}(-\d+|[a-z]+)?$`. Cela couvre un compte rendu daté (`2026-06-20.md`) et ses variantes (`2026-06-20b.md`, `2026-05-24-2.md` pour plusieurs fichiers le même jour). La règle est cohérente avec celle des dates de l'en-tête, qui exige le même format à tirets. **Fichiers seulement** : un dossier ne bénéficie pas de cette exception.

### Périmètre du contrôle

- **Dossiers** : tous contrôlés pour leur nom, sauf ceux que le parcours ignore.
- **Fichiers** : seuls les `.md` sont contrôlés. Les autres extensions ne sont ni nommées, ni ouvertes.

### Ce qui est ignoré au parcours

Le programme ne descend pas dans, et ne signale pas :

- les fichiers et dossiers cachés, dont le nom commence par `.` : `.git`, `.claude`, `.gitkeep`... ;
- les dossiers transitoires ou de dépendances : `tmp` (donc `1.depot/tmp/`), `node_modules`, `vendor`, `__pycache__` ;
- le dossier `vibe_coding` (donc `5.productions/vibe_coding/`) : le code suit les conventions de son langage, pas celles de l'espace de travail ;
- les liens symboliques, dossiers comme fichiers ;
- **les chemins ignorés par git** (`.gitignore`), si le dossier est sous git. Une seule interrogation de git, facultative : sans git, le programme s'en passe sans rien dire.

`--no-gitignore` réinclut les chemins ignorés par git. Passer un chemin précis (`validateur.py 3.connaissances`) restreint le parcours à cette zone, et permet aussi de contrôler un dossier que le parcours ignore d'ordinaire (`validateur.py 5.productions/vibe_coding`).

## 2. En-tête YAML

Règle : si un fichier `.md` commence par une ligne `---`, il a un en-tête, et celui-ci doit être :

- **fermé** par une ligne `---` finale. Sinon : `en-tête non fermé (manque le --- final)` ;
- **lisible** en YAML. Sinon : `YAML invalide : <détail>`. Piège fréquent : une valeur sans guillemets qui contient un deux-points suivi d'une espace, par exemple `description: Ce que je retiens : le retour donné à l'élève`. Il faut mettre la valeur entre guillemets doubles.

L'**absence** d'en-tête est acceptée. Le validateur ne réclame aucun champ : il ne juge que la bonne formation du bloc, pas son contenu (hors champs date, ci-dessous).

## 3. Champs date de l'en-tête

Le validateur lit l'en-tête ligne à ligne et inspecte chaque ligne de la forme `clé: valeur`.

### Quelles clés sont concernées

Une clé est traitée comme une date si elle correspond, sans tenir compte de la casse, à : `date`, `date<séparateur><suffixe>` (`date_created`, `date-publication`), `published`, `created`, `updated`, `modified`.

### Clé conforme

Minuscules, avec `_` comme séparateur : `date`, `date_<suffixe>`, `published`, `created`, `updated`, `modified`. Une clé comme `date-creation` (tiret) ou `Date` (capitale) est signalée, avec la suggestion de sa forme conforme (`date_creation`).

### Valeur conforme : ISO 8601, à trois granularités

La valeur, guillemets retirés, doit suivre `^\d{4}(-\d{2}(-\d{2})?)?$` : `AAAA-MM-JJ`, `AAAA-MM` ou `AAAA`. Sont en violation :

- la **valeur vide** : retirer le champ, ou le remplir avec une date ISO ;
- la **valeur non ISO** : tout format local ou en toutes lettres (`22/04/2026`, `22 avril 2026`...). Le rapport propose une conversion quand le format est reconnu : `JJ/MM/AAAA`, `AAAA/MM/JJ` et `JJ.MM.AAAA` deviennent `AAAA-MM-JJ`. Cas ambigu, jamais converti : `07-02-2025`, qui peut se lire 7 février ou 2 juillet.

## En résumé

| Objet | Règle | Exception |
|---|---|---|
| Nom de dossier | minuscules + underscore ; segments en minuscules, acronyme en capitales ou numéro pointé ; préfixe `N.` admis | préfixe `_` |
| Nom de fichier `.md` | comme un dossier | préfixe `_`, fichiers en capitales, noms-dates |
| En-tête | s'il existe : fermé et lisible en YAML | absence acceptée |
| Clé de date | minuscules + séparateur `_` | aucune |
| Valeur de date | `AAAA`, `AAAA-MM` ou `AAAA-MM-JJ` | aucune (champ vide : le retirer) |

Tout le reste (autres extensions, fichiers cachés, `tmp`, `node_modules`, `vendor`, `__pycache__`, `vibe_coding`, liens symboliques) est hors champ : ni parcouru, ni signalé.

## Codes de sortie et rapport structuré

Le programme rend `0` quand tout est conforme et `1` dès qu'il y a une violation ou que le chemin est introuvable. Avec `--json`, chaque anomalie porte un code stable : `file.invalid_name`, `dir.invalid_name`, `frontmatter.unclosed`, `frontmatter.invalid_yaml`, `date.invalid_key`, `date.empty_value`, `date.invalid_value`. Un renommage suggéré s'accompagne de points d'attention : `check_references` (des fichiers citent peut-être l'ancien nom), `case_only_rename` (seule la casse change, à manier avec prudence sous Mac et Windows), `target_exists` (un fichier porte déjà le nom suggéré).
