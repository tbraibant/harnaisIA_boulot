---
name: fiche
description: "Crée une fiche dans 3.connaissances/, ouverte par un en-tête toujours identique : une fiche écrite dans mes mots (méthode, idée, concept, outil, lecture) dans notes/, ou la source d'un autre, gardée intacte, dans bibliotheque/. Sert aussi à ajouter l'en-tête à un fichier qui n'en a pas. Se déclenche sur « fais-en une fiche », « fais une fiche sur... », « range cette source dans ma bibliothèque », « ajoute l'en-tête à ce fichier », ou /fiche [sujet ou fichier]."
---

# Fiche

Skill minimale, sans dépendance externe : elle ne lit que les fichiers de ce dossier et sa propre liste de types (`references/types.md`). Elle range dans `3.connaissances/` deux sortes de fichiers, ouverts par le même en-tête.

## Deux gestes

- **Digérer**, dans `3.connaissances/notes/` : ce que je formule moi-même, une idée par fichier (une méthode, une idée, un concept, un outil, ce que je retiens d'une lecture).
- **Cataloguer**, dans `3.connaissances/bibliotheque/` : le texte d'un autre, gardé intact, sans résumé ni commentaire (type `source`).

## L'en-tête

Chaque fiche commence par ce bloc, sans rien avant lui. Exemple :

```yaml
---
type: lecture
description: "Ce que je retiens de ma lecture sur l'évaluation formative : à quoi sert le retour donné à l'élève."
date_created: 2026-01-31
source: "Inside the Black Box, 1998"
author: "Paul Black et Dylan Wiliam"
---
```

- `type` : toujours. Une valeur de `references/types.md`, sans guillemets.
- `description` : toujours. Une phrase qui dit de quoi parle la fiche, avec les mots que j'emploierais pour la chercher.
- `date_created` : toujours. Le jour où la fiche entre dans le dossier, au format `AAAA-MM-JJ`, sans guillemets. Si tu ne connais pas la date du jour, demande-la-moi, ne l'invente jamais.
- `source` et `author` : obligatoires pour les types que `references/types.md` marque « oui », permis ailleurs quand la fiche s'appuie sur une œuvre précise. Tu me les demandes, tu ne les inventes jamais.

Quatre règles gardent l'en-tête lisible par une machine :

1. Seulement ces cinq clés, écrites exactement ainsi et dans cet ordre. Aucune autre (`title`, `tags`, `date`...).
2. `description`, `source` et `author` toujours entre guillemets doubles. Sans eux, un deux-points suivi d'une espace dans la phrase casse l'en-tête. Si le texte contient un guillemet double, remplace-le par des guillemets français (« »).
3. Jamais de clé vide : une clé sans valeur se retire.
4. Une clé par ligne, et une ligne `---` seule avant et après le bloc.

## Ce qu'elle fait

1. Choisit le geste, digérer ou cataloguer. En cas de doute, me le demande en une phrase.
2. Choisit le type dans `references/types.md`, en réutilisant un type existant dès qu'il convient. Si aucun ne convient, me propose un nouveau type (un mot, en minuscules, sans accent, au singulier) et, seulement après mon accord, ajoute sa ligne au tableau avant d'écrire la fiche.
3. Pour digérer : me demande de dire l'idée en une phrase, avec mes mots. Si je sèche, m'en propose une, que je reformule ou corrige. Si la phrase ne vient toujours pas, la matière n'est pas mûre : le dit et ne crée rien. S'il y a plusieurs idées, propose la découpe et me laisse trancher. Rédige ensuite dans mes mots, sans passage recopié, l'idée en tête puis un exemple concret, et me montre le brouillon avant d'écrire le fichier.
4. Pour cataloguer : copie le texte tel quel sous l'en-tête, sans le résumer, le corriger ni le commenter. Si la source est un fichier qui n'est pas du texte (PDF, image), le laisse intact dans `3.connaissances/bibliotheque/` et crée à côté une notice du même nom en `.md`, faite de l'en-tête et d'une ligne qui nomme le fichier.
5. Écrit le fichier dans le dossier du type : l'en-tête, puis `# Titre` dans la forme prévue par `references/types.md`, puis le contenu. Le nom du fichier dit le sujet, en minuscules, sans accents, mots séparés par des underscores, sans date. N'écrase aucun fichier existant sans le dire.
6. Relit l'en-tête écrit, ligne par ligne, contre les quatre règles ci-dessus, vérifie que le `type` figure dans le tableau et que la date a la forme `AAAA-MM-JJ`, corrige si besoin, puis me confirme le chemin du fichier.

Sur « ajoute l'en-tête à ce fichier », elle pose l'en-tête en haut d'un fichier existant de `3.connaissances/`, à partir de son contenu et de mes réponses, sans toucher au reste. Pour `date_created`, elle me demande quand le fichier a été créé ; si je ne le sais plus, elle met la date du jour.

## Règle

Pas d'idée dite en une phrase, pas de fiche : l'en-tête range une fiche, il ne la pense pas à ma place. Une source se range sans être retouchée.

## Installation

À faire une seule fois, quand la skill vient d'être intégrée.

1. Si `AGENTS.md` existe à la racine, ajoute à la fin de sa section « Conventions » la puce suivante, sauf si elle y figure déjà :

   ```markdown
   - **En-tête des fiches.** Tout fichier Markdown de `3.connaissances/` commence par un en-tête (`type`, `description`, `date_created`, plus `source` et `author` quand la fiche vient d'un autre). Pour y créer ou y ranger un fichier, passe par la skill `fiche`. Pour y chercher, lis d'abord les en-têtes avant d'ouvrir les fichiers en entier.
   ```

2. Cherche dans `3.connaissances/notes/` et `3.connaissances/bibliotheque/` les fichiers Markdown qui n'ont pas encore d'en-tête, et donne-m'en la liste. Laisse de côté ceux dont les champs sont restés vides (`< >`). Propose-moi de leur ajouter l'en-tête, un fichier à la fois, sans toucher à leur contenu, et n'ajoute rien sans mon accord.
