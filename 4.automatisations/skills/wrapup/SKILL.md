---
name: wrapup
description: "Clôt une séance de travail en deux gestes enchaînés : une entrée dans JOURNAL.md, puis la sauvegarde par git, journal compris. Se déclenche sur « on clôture », « j'ai fini pour aujourd'hui », « termine la séance », ou /wrapup. Pour le journal seul, c'est journaling ; pour la sauvegarde seule, c'est git."
---

# Clôture de séance

Cette skill ne produit rien elle-même : elle enchaîne deux autres skills, dans un ordre qui compte. Le journal s'écrit d'abord, pour que la sauvegarde l'emporte avec le reste.

Ma demande de clôture vaut demande explicite pour les deux : `journaling` peut écrire son entrée et `git` créer son commit sans que je le redise.

## Ce qu'elle fait

1. Fait le tour de la séance, à partir de la conversation : ce qui a été produit, modifié ou décidé, et dans quels dossiers. Elle me le résume en trois lignes au plus et me laisse corriger.
2. Ouvre `4.automatisations/skills/journaling/SKILL.md` et le suit, pour écrire une seule entrée qui couvre la séance entière. Elle me montre l'entrée écrite.
3. Si la séance a créé un sous-dossier ou changé le rôle d'un dossier, me le signale en une ligne : l'`AGENTS.md` concerné est peut-être à mettre à jour. Elle ne le modifie pas elle-même.
4. Ouvre `4.automatisations/skills/git/SKILL.md` et suit sa section « Sauvegarder ». Le message du commit commence par `Clôture du <date> :`, suivi de ce qui a changé dans le contenu.
5. Me confirme en trois lignes : l'entrée ajoutée au journal, le point de retour créé, et l'endroit où mon travail existe, sur ma machine seulement ou aussi en ligne.

## S'il manque une skill

- Sans `journaling` : elle me le dit et passe à la sauvegarde. Rien n'est noté dans le journal.
- Sans `git` : elle écrit le journal, puis me dit que rien n'est sauvegardé, et que la skill `git` du kit s'en charge une fois intégrée.
- Sans les deux, elle n'a rien à enchaîner : elle me le dit et s'arrête.

## Règle

Elle ne se lance jamais d'elle-même, même si la séance semble finie. Elle ne refait pas le travail des deux skills et ne redéfinit ni la forme d'une entrée de journal, ni celle d'un message de commit : ce sont leurs fichiers qui font foi.

Si `git` s'arrête sur un secret, un fichier lourd ou un conflit, la clôture s'arrête avec elle. Le journal est écrit, la sauvegarde attend ma décision.

## Liaison avec les autres skills

`wrapup` a besoin de `journaling` et de `git`, qu'elle déclenche : c'est la seule skill du dossier à en déclencher d'autres, les autres se contentant de suggérer. `git` propose à son tour `validateur`, si elle est intégrée. `wrapup` ferme la séance que `daily` ouvre : ce qu'elle fait noter aujourd'hui est ce que `daily` relira la prochaine fois.
