---
name: creer_skill
description: "Crée une nouvelle skill dans 4.automatisations/skills/ à partir d'une procédure que je répète, puis l'inscrit dans AGENTS.md. Sert aussi à vérifier une skill existante qui se déclenche mal. Se déclenche sur « crée une skill », « fais-moi une skill pour... », « transforme cette méthode en skill », « vérifie ma skill », « ma skill ne se déclenche pas », ou /creer_skill [intention ou dossier]."
---

# Créer une skill

Skill minimale, sans dépendance externe : elle ne lit que `AGENTS.md`, les skills déjà rangées dans `4.automatisations/skills/` et son propre gabarit (`references/gabarit_skill.md`).

## Ce qu'est une skill ici

Une procédure que je répète, plus les phrases qui la déclenchent. Elle tient dans un dossier `4.automatisations/skills/<nom>/`, qui contient un fichier `SKILL.md` en deux parties :

- **L'en-tête** dit ce que la skill produit et quand elle sert. Il devient la ligne de la skill dans `AGENTS.md`, lue au début de chaque session, que la skill serve ou non. Il doit donc rester court.
- **Le corps** dit comment faire. Il n'est lu que le jour où la skill sert.

## L'en-tête

Le fichier commence par ce bloc, sans rien avant lui. Exemple :

```yaml
---
name: bulletin
description: "Rédige le commentaire de bulletin d'un élève à partir de mes notes de conseil de classe, dans mon ton. Se déclenche sur « écris le commentaire de bulletin de... », « fais les bulletins de la classe », ou /bulletin [élève ou classe]."
---
```

Quatre règles le gardent lisible par une machine :

1. Seulement ces deux clés, `name` puis `description`.
2. `name` est le nom du dossier, à l'identique : en minuscules, sans accents, mots séparés par des underscores.
3. `description` toujours entre guillemets doubles. Sans eux, un deux-points suivi d'une espace dans la phrase casse l'en-tête, et la skill ne se déclenche plus sans rien signaler. Si le texte contient un guillemet double, remplace-le par des guillemets français (« »).
4. `description` dit d'abord ce que la skill produit, puis « Se déclenche sur », deux à quatre phrases que je dirais vraiment, et enfin `/nom`. Elle ne raconte pas le déroulé, qui vit dans le corps. Environ 400 caractères suffisent.

## Ce qu'elle fait

1. Part de ce qui existe. Si la conversation contient déjà la méthode (« transforme ça en skill »), elle la reprend sans me reposer les questions dont la réponse est là. Sinon elle me pose ces quatre questions, une à la fois :
   - Qu'est-ce que la skill doit produire, concrètement ?
   - Quelles phrases est-ce que je dirais pour la lancer ?
   - Où va le résultat, et sous quelle forme (un fichier, à quel endroit, ou une réponse dans la conversation) ?
   - Qu'est-ce qu'elle ne doit jamais faire ?
2. Relit la liste « Skills disponibles » d'`AGENTS.md`. Si une skill couvre déjà le besoin, elle me le dit et me propose de la compléter plutôt que d'en créer une voisine : deux skills aux déclencheurs proches se gênent. Si une skill est seulement proche, la description de la nouvelle dit ce qui les distingue.
3. Me propose un nom et attend mon accord.
4. Rédige le brouillon à partir de `references/gabarit_skill.md`, le corps d'abord, la description en dernier, selon les règles de la section « Écrire le corps ». Me montre le brouillon entier avant d'écrire le moindre fichier.
5. Après mon accord, crée le dossier `4.automatisations/skills/<nom>/` et y écrit `SKILL.md`. Une skill créée ici ne passe pas par `1.depot/`, réservé à ce qui arrive d'ailleurs. N'écrase aucun dossier existant sans le dire.
6. Inscrit la skill dans la liste « Skills disponibles » d'`AGENTS.md`, sous la forme « chemin du dossier : rôle en une phrase. Se déclenche par... », tirée de l'en-tête. Si la ligne « aucune skill pour l'instant » s'y trouve encore, elle la remplace.
7. Relit l'en-tête écrit, ligne par ligne, contre les quatre règles ci-dessus. Si la skill `validateur` est intégrée, la passe sur le nouveau dossier et me rend son verdict.
8. Me donne trois phrases à essayer dans une nouvelle conversation, celle-ci connaissant déjà la skill : deux qui doivent la déclencher, et une phrase voisine qui ne doit pas. Si la skill reste muette, la description est trop timide, elle y ajoute mes mots. Si elle se déclenche à tort, elle resserre. Toute correction de la description se reporte sur la ligne d'`AGENTS.md`.
9. Termine en suggérant : « pour garder une trace, dis-moi "note ça dans mon journal" ».

Sur « vérifie ma skill » ou « ma skill ne se déclenche pas », elle ne crée rien. Elle relit le `SKILL.md` désigné contre les quatre règles de l'en-tête et celles du corps, compare sa description à sa ligne dans `AGENTS.md`, me dit ce qui s'écarte, et ne corrige qu'avec mon accord.

## Écrire le corps

- **Court.** Un écran de texte, deux au plus. Un gabarit ou une longue liste part dans un sous-dossier `references/`, et le corps dit à quel moment l'ouvrir.
- **La raison avec la règle.** Une consigne dont on comprend le pourquoi s'applique mieux qu'un ordre en majuscules.
- **Lisible par n'importe quel moteur.** Elle décrit le geste (« ouvre et lis ce fichier », « cherche sur le web ») sans nommer l'outil d'un moteur précis ni un dossier qui lui est propre. Pas d'import par `@fichier` : certains moteurs ne le lisent pas, et la consigne disparaît sans erreur.
- **Chemins relatifs à la racine**, jamais le chemin complet de ma machine.
- **Rien d'inventé.** Une date, un nom ou une source qui manque se demande.
- **Ce qui se fait une seule fois**, à l'arrivée de la skill, va dans une section `## Installation`.
- **En prose par défaut.** Un petit programme ne se justifie que pour un geste répétitif et exact (compter, renommer, contrôler). Elle me le propose avant de l'écrire, parce qu'il demande `uv` sur ma machine.

## Règle

Pas de procédure répétée, pas de skill. Si la chose n'a été faite qu'une fois, ou si elle tient en une phrase, une ligne dans `AGENTS.md` ou dans `PERSONA.md` suffit : elle me le dit et ne crée rien.
