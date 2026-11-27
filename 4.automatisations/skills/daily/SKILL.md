---
name: daily
description: "Fait le point au début d'une séance de travail : où j'en étais, ce qui attend d'être trié ou repris, et trois choses au plus par lesquelles commencer, à partir de mon journal et de mes dossiers. N'écrit aucun fichier. Se déclenche sur « fais le point », « où j'en suis ? », « on reprend, par quoi je commence ? », ou /daily."
---

# Le point du jour

Skill minimale, sans dépendance externe : elle ne lit que ce que le dossier contient déjà, et répond dans la conversation. Elle n'écrit, ne range et ne lance rien. C'est elle qui rend le journal utile : il est enfin relu.

## Ce qu'elle fait

1. Lit les premières entrées de `JOURNAL.md`, à la racine, les plus récentes étant en haut. Cinq suffisent : elle ne charge pas le fichier entier. Si un sous-dossier a son propre `JOURNAL.md`, elle en lit la première entrée.
2. Regarde ce qui attend, sans ouvrir les fichiers en entier :
   - `1.depot/` : ce qui s'y trouve encore, puisque rien ne doit y rester. Elle laisse de côté `1.depot/tmp/`.
   - `5.productions/vibe_coding/` : pour chaque projet, la ligne de statut de son `AGENTS.md`.
   - `5.productions/cours/` : les séquences citées dans les dernières entrées du journal.
   - `2.recherches/` : le nom des sujets ouverts.
   - `3.connaissances/notes/` : les fiches qui portent une section « Prochaine étape », signe d'une exploration à reprendre.
3. Me rend le point, sur un seul écran, dans cet ordre :

   ```markdown
   # Le point du <date>

   ## Où j'en étais
   <deux ou trois lignes, tirées du journal, avec la date de la dernière entrée>

   ## Ce qui attend
   - <élément> : <ce que le fichier en dit>

   ## Par quoi commencer
   1. <proposition> : <la raison, en quelques mots>
   ```

   Trois propositions au plus dans la dernière section. Une section sans rien à dire se retire.
4. Me demande laquelle je choisis, et s'arrête là. Elle ne commence aucune des trois d'elle-même.

## Règle

Elle rapporte ce que les fichiers disent, et rien d'autre. Elle n'invente ni tâche, ni échéance, ni priorité : une proposition s'appuie toujours sur une ligne qu'elle peut me citer. Si elle ne connaît pas la date du jour, elle me la demande plutôt que de calculer une ancienneté au hasard.

Si le journal est vide ou ancien, elle me le dit en premier : le point ne vaut que ce que vaut le journal.

## Liaison avec les autres skills

`daily` lit ce que les autres laissent : les entrées de `journaling`, le statut des projets préparés par `conception_numerique`, la section « Prochaine étape » des fiches d'`exploration_perso`. Elle fonctionne sans elles, sur ce qu'elle trouve.
