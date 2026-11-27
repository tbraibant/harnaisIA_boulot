---
name: conception_numerique
description: "Cascade allégée pour concevoir un petit outil ou une petite appli avant de la vibe-coder, du besoin au plan d'exécution : IDEA.md (questions, avis de nécessité, critique du brouillon) puis, sans nouvelle question de fond, PLAN.md et AGENTS.md. Peut conclure qu'une app n'est pas nécessaire, l'utilisateur garde le dernier mot. Écrit dans 5.productions/vibe_coding/<projet>/. Argument obligatoire au lancement : le besoin, ou un pitch dont la phase 1 dégage le besoin. Se déclenche par /conception_numerique <besoin>."
---

# Conception numérique, du besoin au plan d'exécution

Trois fichiers, deux phases : **IDEA** (questions, le pourquoi et le quoi) → **PLAN** (dérivé, l'arborescence et les étapes) → **AGENTS** (dérivé, la fiche projet). Une question à la fois. Aucun fichier écrit avant la fin de sa phase.

## Pré-requis : argument obligatoire

S'invoque avec un besoin : `/conception_numerique mes élèves oublient de rendre leurs travaux`. Un pitch de solution est accepté (`/conception_numerique un petit site pour partager mes ressources de cours`) : la phase 1 remonte au besoin qu'il sert.

Si invoqué sans argument, affiche exactement : *« Ce skill démarre à partir d'un besoin. Relance avec : `/conception_numerique <ton besoin>`, par exemple `/conception_numerique mes élèves oublient de rendre leurs travaux`. »* Arrête-toi là.

## Setup

Une seule question logistique avant le fond :

> *« Quel nom court pour ce projet ? Il sert de nom de dossier (minuscules, underscores, sans accents). »*

Ne crée `5.productions/vibe_coding/<nom>/docs/` qu'au moment d'écrire `IDEA.md` : si la conception s'arrête à l'avis de nécessité, rien n'est créé.

## Phase 1 : IDEA.md (questions)

Pose une question à la fois, du pourquoi vers le comment. Si l'argument décrit une solution, ta première question remonte au besoin qu'elle sert. Couvre, dans cet ordre :
- besoin : qui le rencontre, dans quelle situation, ce qui coince aujourd'hui, comment c'est contourné
- critère de succès (à quoi tu reconnaîtras que le besoin est satisfait)
- public et contexte d'usage

**Avis de nécessité.** Une fois ces trois points cernés, dis en deux ou trois phrases si une app est la bonne réponse. Si un outil existant, un tableur, un formulaire, un modèle de document ou un changement de pratique suffit, nomme-le et dis pourquoi il suffirait. Puis demande : *« Tu poursuis la conception de l'app, ou tu t'arrêtes là ? »* Pose la question à chaque fois, même si l'app te paraît justifiée.
- Arrêt : résume le besoin et l'alternative en trois puces au plus, n'écris aucun fichier, termine le skill.
- Poursuite : ne rediscute pas l'avis. Continue, et consigne l'alternative écartée dans `IDEA.md`.

Puis continue, une question à la fois :
- périmètre (ce que ça fait, ce que ça ne fait pas)
- **suggestions** : propose jusqu'à trois fonctionnalités de plus, une ligne chacune (ce qu'elle fait, le besoin ou le critère de succès qu'elle sert, la complexité qu'elle ajoute). Zéro est une réponse valable ; aucune ne reprend ce que le périmètre exclut. Demande lesquelles retenir ; les retenues rejoignent le périmètre.
- comportement observable (à quoi ça ressemble, comment on s'en sert, écran par écran si pertinent)
- outil ou stack envisagée, en langage simple (un site, un script, un tableur augmenté, une appli...)
- une contrainte réelle (temps, compétence technique, hébergement)

Si la réponse est « passe » ou « pas important », n'y reviens pas.

**Critique du brouillon.** Quand la matière est suffisante, assemble le brouillon d'`IDEA.md` sans l'écrire sur disque. Ouvre `references/critique_idee.md`, à côté de ce fichier : il porte la mission du critique.
- Si ton moteur dispose de sous-agents, confie-lui cette mission avec le brouillon et rien d'autre, ni la conversation ni ton avis de nécessité : sa valeur tient à ce qu'il découvre l'idée sur pièce.
- Sinon, fais la critique toi-même en suivant la même mission, et dis-le : elle n'était pas aveugle.

Restitue le rapport sans le filtrer ni l'adoucir, puis demande : *« Qu'est-ce que tu retiens ? »* Les points retenus modifient le brouillon ; les autres rejoignent les alternatives écartées.

Écris `5.productions/vibe_coding/<nom>/docs/IDEA.md` : titre, besoin (situation, difficulté, contournement), critère de succès, public, alternatives écartées (avec la raison, et « avis de non-nécessité passé outre » le cas échéant), périmètre in/out, comportement, stack, contrainte.

Résume en 3 à 5 puces, demande : *« Quelque chose à ajuster avant le plan, ou je continue ? »* Attends le go.

## Phase 2 : PLAN.md (dérivé, sans nouvelle question de fond)

Relis `IDEA.md`. Sans nouvelle question sur le fond (seulement, si besoin, sur l'ordre des étapes), écris `5.productions/vibe_coding/<nom>/PLAN.md` :
- arborescence cible (tous les fichiers, tous les dossiers)
- décisions techniques clés, en une ligne chacune
- étapes d'implémentation dans l'ordre, chacune avec un critère de vérification concret (« terminée quand... »)
- un test final qui vérifie le critère de succès d'`IDEA.md`

Résume en 3 puces, demande : *« Cette architecture te convient, ou tu ajustes avant la fiche projet ? »* Attends le go.

## Phase 3 : AGENTS.md (dérivé, terminal)

Relis `IDEA.md` et `PLAN.md`. Sans nouvelle question, écris `5.productions/vibe_coding/<nom>/AGENTS.md` :
- titre du projet + une phrase (ce que ça fait, pour qui)
- stack en une ligne, statut en une ligne (ex. « conception terminée, code à venir »)
- tableau des fichiers persistants et leur rôle (`docs/IDEA.md`, `PLAN.md`, `AGENTS.md`, `CLAUDE.md` si présent)
- une ligne de tri : un changement de besoin touche `IDEA.md`, un changement d'implémentation touche `PLAN.md`

Ne crée pas de `CLAUDE.md` ici : si le hook `.claude/hooks/ensure_claude_bridge.py` est installé, il s'en charge tout seul ; sinon, c'est à l'utilisateur de décider s'il en a besoin.

Affiche :
```
Trois fichiers produits dans 5.productions/vibe_coding/<nom>/ :
- docs/IDEA.md : besoin, vision et périmètre
- PLAN.md : arborescence et étapes
- AGENTS.md : fiche projet, source de vérité

Prêt à vibe-coder : demande à ton IA d'exécuter PLAN.md étape par étape.
```

Termine en suggérant : « pour garder une trace, dis-moi "note ça dans mon journal" ».

## Règles transverses

- Une question par message, le récap inter-phase excepté.
- N'écris jamais un fichier avant la fin de sa phase.
- Le besoin est le contrat : une fois `IDEA.md` validé, les ajustements restent cohérents avec lui.
- Si l'utilisateur passe une question, laisse `(non précisé)` plutôt que d'inventer.
- Pas d'accents dans les noms de fichiers ou de dossiers créés.
