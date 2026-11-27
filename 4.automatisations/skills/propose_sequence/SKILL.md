---
name: propose_sequence
description: "Propose une courte séquence pédagogique (2 à 4 activités liées par une progression) sur un sujet donné, à partir de qui je suis (IDENTITE.md), de comment je veux qu'on m'aide (PERSONA.md) et de la méthode que je pratique (section de IDENTITE.md). Se déclenche sur « propose-moi une séquence sur... », « idée de séquence pour... », ou /propose_sequence [sujet]."
---

# Propose une séquence

Skill minimale, sans dépendance externe : elle ne lit que les fichiers déjà présents dans ce dossier (`AGENTS.md`, `IDENTITE.md`, `PERSONA.md`) et son propre gabarit de sortie (`references/gabarit_sequence.md`).

## Ce qu'elle fait

1. Lit `IDENTITE.md` et `PERSONA.md`, à la racine, pour connaître le public et la manière d'aider attendue.
2. Si la section « Une méthode pédagogique que j'aime utiliser » d'`IDENTITE.md` est remplie, ancre la séquence proposée sur cette méthode plutôt que d'en inventer une neutre. Une section restée à `(à compléter)` ou `(non précisé)` ne compte pas.
3. Propose UNE séquence sur le sujet donné, au format de `references/gabarit_sequence.md` : un objectif de séquence, puis 2 à 4 activités liées par une progression, chacune avec son propre objectif, un déroulé en 2-3 étapes et une durée réaliste qui tient compte de la contrainte de classe notée dans `IDENTITE.md`.
4. Justifie en une phrase pourquoi cette progression convient à CE public précis, pas à un public générique, et en une autre pourquoi chaque activité prépare la suivante.
5. Demande : « je la note dans un fichier ? ». Si oui, écrit `5.productions/cours/sequence_<slug>.md` au format du gabarit, sans écraser un fichier existant sans le dire. Le `<slug>` reprend le sujet en minuscules, sans accents, mots séparés par des underscores.
6. Termine en suggérant : « pour garder une trace, dis-moi "note ça dans mon journal" ».

## Règle

Une séquence à la fois, jamais une liste. Le choix se discute, il ne se collectionne pas.
