---
name: journaling
description: "Ajoute une entrée compacte à JOURNAL.md, la plus récente en haut, résumant ce qui vient d'être produit dans ce dossier. Se déclenche uniquement sur demande explicite : « note ça dans mon journal », « journalise ce qu'on vient de faire », « mémorise ça dans le journal », ou /journaling."
---

# Journaling

Skill minimale, sans dépendance externe : elle relit `JOURNAL.md`, à la racine, et la dernière production de la conversation (par exemple un projet préparé par `conception_numerique`, ou le montage du dossier lui-même).

## Ce qu'elle fait

1. Résume en une ou deux lignes ce qui vient d'être fait : quoi, pour quel usage, avec un renvoi au fichier produit s'il y en a un.
2. Insère cette entrée **en tête** de `JOURNAL.md` (la plus récente en haut, juste sous le texte d'introduction du fichier), sous un titre `## <date>` au format `AAAA-MM-JJ` (à demander si elle n'est pas connue, jamais inventée).
3. Ne réécrit jamais les entrées existantes.

## Règle

Une ligne dense vaut mieux qu'un paragraphe. Le journal sert à retrouver le fil plus tard, pas à tout raconter.

Ne s'active jamais de sa propre initiative, ni en fin de séance, ni après une production : uniquement sur demande explicite formulée dans le message de l'utilisateur. Une demande de clôture adressée à la skill `wrapup`, si elle est intégrée, en est une.

## Liaison avec les autres skills

Au terme de son travail, une skill de production (`conception_numerique` pour un projet préparé, `propose_sequence` pour une séquence, si elle est intégrée) *suggère* d'en garder une trace ici, elle ne déclenche jamais `journaling` elle-même. Les skills restent indépendantes (`journaling` fonctionne seule, sur n'importe quelle production), mais s'enchaînent naturellement dans ce dossier si l'utilisateur suit la suggestion.
