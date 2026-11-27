---
name: validateur
description: "Contrôle par un petit programme, sans rien modifier, le nom des fichiers et des dossiers et l'en-tête des fichiers Markdown, dates comprises, sur tout le dossier ou sur une partie. Se déclenche sur « passe le validateur », « vérifie le nommage », « vérifie mes en-têtes », « mon dossier est-il en ordre ? », ou /validateur [dossier ou fichier]."
---

# Validateur

Seule skill de ce dossier qui ne tient pas en prose : elle lance un programme, `scripts/validateur.py`. Ce programme est déterministe : les mêmes fichiers donnent le même verdict, à chaque passage. Il tourne sur ma machine, ne lit que mes fichiers et n'en envoie rien nulle part. Le contrôle ne coûte donc aucun token : seul son rapport, quelques lignes, est lu par l'IA. `uv` le lance, et lui fournit Python et la bibliothèque dont il a besoin.

## Ce qu'elle fait

1. Lance le programme depuis la racine, sur tout le dossier ou sur le chemin que je donne :

   ```
   uv run 4.automatisations/skills/validateur/scripts/validateur.py
   uv run 4.automatisations/skills/validateur/scripts/validateur.py 3.connaissances
   uv run 4.automatisations/skills/validateur/scripts/validateur.py 3.connaissances/notes/ma_fiche.md
   ```

   Avec `--group`, les anomalies sont rangées par famille, ce qui se lit mieux quand elles sont nombreuses.

2. Lit le rapport : une ligne `!! chemin (nature): raisons` par anomalie, un décompte, puis « Tout est OK. » quand il n'y en a aucune. Le programme contrôle trois choses, détaillées dans `references/convention.md` :
   - le **nom** des dossiers et des fichiers Markdown : minuscules, mots séparés par des underscores, sans espace, sans accent, sans tiret ;
   - l'**en-tête** des fichiers Markdown : s'il y en a un, il est fermé par sa ligne `---` et lisible par une machine. Un fichier sans en-tête est admis ;
   - les **dates** de l'en-tête : `AAAA-MM-JJ`, `AAAA-MM` ou `AAAA`, jamais vides.

3. Me rend le verdict en langage simple : combien de fichiers et de dossiers ont été vérifiés, quelles anomalies, et pour chacune la correction que le rapport suggère.

4. Ne corrige qu'avec mon accord. Un en-tête ou une date se corrigent dans le fichier, sans toucher au reste. Pour un renommage, cherche d'abord les fichiers qui citent l'ancien nom, me montre la liste, puis renomme et corrige ces mentions dans le même geste.

5. Relance le programme après les corrections, jusqu'à « Tout est OK. », et me le confirme.

## Règle

Le programme constate, il ne corrige pas et ne juge pas le fond : un fichier bien nommé dont le contenu est faux passe sans bruit. Sur la forme, c'est son verdict qui fait foi, pas l'impression de l'IA qui a écrit le fichier. Tant qu'il n'a pas rendu « Tout est OK. », ne m'annonce pas un dossier en ordre.

Il ne regarde ni les fichiers et dossiers cachés, ni `1.depot/tmp/`, ni le code de `5.productions/vibe_coding/`, qui suit les conventions de son langage.

## Installation

À faire une seule fois, quand la skill vient d'être intégrée.

1. Vérifie que la commande `uv --version` répond. Si elle ne répond pas, dis-moi que `uv` n'est pas installé, donne-moi la commande officielle de mon système, et arrête-toi là sans rien installer :
   - Mac ou Linux : `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows : `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

2. Lance le programme une première fois sur tout le dossier. Cette fois-là seulement, `uv` télécharge ce qui manque (Python s'il n'est pas là, et la bibliothèque PyYAML) : il faut une connexion et quelques secondes. Ensuite, tout se passe sur ma machine. Rends-moi le verdict, sans rien corriger.

3. Si `AGENTS.md` existe à la racine, ajoute à la fin de sa section « Outillage » la puce suivante, sauf si elle y figure déjà :

   ```markdown
   - **Validateur.** Un programme contrôle le nom des fichiers et des dossiers et l'en-tête des fichiers Markdown, sans rien modifier : `uv run 4.automatisations/skills/validateur/scripts/validateur.py [chemin]`. Passe par la skill `validateur` quand je le demande, et propose-le-moi après avoir créé ou renommé plusieurs fichiers. En plus de la convention de nommage de ce fichier, il admet les acronymes en capitales (`fiche_IA.md`), le préfixe `_` (`_sources/`) et les noms-dates (`2026-06-20.md`).
   ```
