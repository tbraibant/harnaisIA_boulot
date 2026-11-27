---
name: creation_agents_md
description: "Écrit l'AGENTS.md d'un sous-dossier qui a ses propres règles, court et sans redite du parent, ou vérifie un AGENTS.md existant contre le contenu réel de son dossier. Se déclenche sur « crée l'AGENTS.md de ce dossier », « ce dossier a besoin d'un AGENTS.md », « vérifie cet AGENTS.md », « mon AGENTS.md est-il à jour ? », ou /creation_agents_md [dossier]."
---

# Création d'un AGENTS.md

Skill minimale, sans dépendance externe : elle ne lit que le dossier visé, son contenu et les `AGENTS.md` placés au-dessus de lui. Un `AGENTS.md` est ce qu'une IA lit avant de travailler dans un dossier. Il est relu à chaque fois : chaque ligne inutile se paie à chaque session.

## Ce qu'elle fait

1. Lit d'abord l'`AGENTS.md` parent, celui du dossier juste au-dessus, en remontant jusqu'à la racine s'il n'y en a pas plus près. Le parent prime : si ce que je demande le contredit, elle me le signale avant d'écrire quoi que ce soit, et me laisse trancher.
2. Liste le contenu du dossier visé, sur deux niveaux, et n'ouvre que les fichiers dont le nom ne dit pas le rôle.
3. Me pose deux questions, une à la fois, sauf si la réponse est déjà là : à quoi sert ce dossier, et qu'est-ce qu'une IA doit y faire ou ne jamais y faire.
4. Rédige le brouillon selon la section « Ce qu'il contient », me le montre, puis écrit `AGENTS.md` dans le dossier après mon accord. Elle ne crée aucun dossier et n'écrase aucun fichier existant sans le dire.
5. Met à jour le parent : une ligne pour ce sous-dossier, son chemin et son rôle, jamais son contenu interne. Si le parent est l'`AGENTS.md` de la racine et que le dossier change l'architecture, elle me montre la modification avant de la faire.
6. Relit le fichier écrit contre la section « Ce qu'il contient » et me confirme le chemin.

Sur « vérifie cet AGENTS.md », elle ne réécrit rien d'office. Elle compare le fichier au contenu réel du dossier et au parent, puis me rend la liste de ce qui s'écarte : un élément cité qui n'existe plus, un sous-dossier absent, une redite du parent, une règle qui le contredit, un inventaire de fichiers, une introduction qui ne dit rien. Elle propose la version corrigée et ne l'écrit qu'avec mon accord. L'`AGENTS.md` de la racine se vérifie de la même façon, mais ne se réécrit jamais en entier : elle propose les corrections une par une.

## Ce qu'il contient

Dans cet ordre, et rien de plus :

```markdown
# 5.productions/cours/francais_4e

Mes séquences de français pour les quatrièmes, une par fichier.

## Contenu

| Élément | Rôle | Statut |
|---|---|---|
| `evaluations/` | grilles et copies types, son propre `AGENTS.md` | En cours |
| `progression_annuelle.md` | l'ordre des séquences sur l'année, à lire avant d'en proposer une | Terminé |

## Instructions pour l'IA

- Une séquence ne dépasse jamais quatre activités.
- Avant d'en proposer une, lis `progression_annuelle.md`.
```

- **Le titre** est le chemin du dossier depuis la racine.
- **Une ou deux lignes** disent ce que le dossier contient, sans « ce dossier contient ».
- **Le tableau** ne cite que les sous-dossiers et les fichiers dont le nom ne dit pas le rôle. Il ne recense pas tous les fichiers : la liste du dossier suffit pour les trouver, et un inventaire est faux dès le lendemain. Trois statuts : `En cours`, `Terminé`, `À créer`. Sans rien à y mettre, la section se retire.
- **Les instructions** sont des puces, une règle par puce, propres à ce dossier. Sans règle propre, la section se retire.
- **Rien de ce que le parent dit déjà.** Une règle vit à un seul endroit, le plus haut où elle s'applique.
- **Pas de récit** : ni historique, ni date, ni ce qui a été essayé. Le fil du travail va dans `JOURNAL.md`.
- Des titres `##` seulement. S'il en faut un troisième niveau, le fichier est trop long.

## Règle

Pas de règle propre, pas d'`AGENTS.md`. Si le dossier n'a rien à dire qu'on ne lise déjà dans son nom, une ligne dans le parent suffit : elle me le dit et ne crée rien.

Elle n'écrit jamais dans un `CLAUDE.md`. Si un `CLAUDE.md` contenant seulement `@AGENTS.md` existe à la racine et qu'il en manque un à côté du nouvel `AGENTS.md`, elle l'y pose, avec ce seul contenu.

Elle ne refait pas la fiche d'un projet de `5.productions/vibe_coding/` : celle-là est écrite par `conception_numerique`. Elle peut la vérifier.

## Installation

À faire une seule fois, quand la skill vient d'être intégrée.

1. Si `AGENTS.md` existe à la racine, ajoute à la fin de sa section « AGENTS.md = source de vérité » la puce suivante, sauf si elle y figure déjà :

   ```markdown
   - Un sous-dossier qui a ses propres règles reçoit son `AGENTS.md` : passe par la skill `creation_agents_md`. Le parent n'en dit alors qu'une ligne, son chemin et son rôle.
   ```
