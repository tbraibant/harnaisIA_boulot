# Gabarit d'une skill

Squelette à recopier dans le `SKILL.md` de la nouvelle skill. Recopie le contenu du bloc, pas le bloc lui-même, et ne laisse aucun champ entre `< >`. Les sections « Installation » et « Liaison avec les autres skills » se retirent quand elles n'ont rien à dire.

```markdown
---
name: <nom_du_dossier>
description: "<Ce que la skill produit, en une phrase.> Se déclenche sur « <phrase 1> », « <phrase 2> », ou /<nom_du_dossier> [<ce que je lui donne>]."
---

# <Nom lisible de la skill>

<Une ou deux phrases : ce que la skill lit, et ce qu'elle rend.>

## Ce qu'elle fait

1. <Premier geste.>
2. <Geste suivant. Si elle écrit un fichier : à quel endroit, sous quel nom, et la promesse de ne rien écraser sans le dire.>
3. <Dernier geste : ce qu'elle me confirme.>

## Règle

<Ce qu'elle ne fait jamais, avec la raison.>

## Installation

À faire une seule fois, quand la skill vient d'être intégrée.

1. <Geste d'arrivée, par exemple une puce à ajouter dans `AGENTS.md`.>

## Liaison avec les autres skills

<Quelle skill elle suggère à la fin de son travail, ou laquelle la suggère. Elle suggère, elle ne déclenche jamais une autre skill elle-même.>
```
