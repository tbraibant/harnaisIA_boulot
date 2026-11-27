# Espace de travail, agent IA

Point d'entrée : toute IA qui travaille dans ce dossier lit ce fichier avant d'agir. Les deux fichiers précédés de `@` ci-dessous en font partie : si ton moteur ne les importe pas automatiquement, ouvre-les et lis-les avant d'agir.

## Qui je suis

@IDENTITE.md

## Comment je veux que tu m'aides

@PERSONA.md

## Ce dossier

C'est mon espace de travail unique pour tout agent IA : surtout des notes Markdown, organisées selon une logique fonctionnelle (CARPED), non thématique.

## Architecture CARPED

Six blocs conceptuels classés selon le flux du travail, non par thème. Les dossiers sont numérotés dans l'ordre du flux (Dépôt → Recherches → Connaissance → Automatisation → Productions → Editions) ; l'acronyme **CARPED** sert la mémorisation, indépendamment de cet ordre.

### C, Connaissance (`3.connaissances/`)

Le stock, rangé pour être réutilisable hors du contexte qui l'a produit. Les connaissances fruit de recherches ou d'explorations personnelles y sont stockées sous forme de fiches. Il y a deux sous-dossiers bien distincts :

- `bibliotheque/` : les références des autres (articles, extraits, documents), gardées intactes, sans commentaire. On y **catalogue** : choisir et ranger une source, c'est la voix de l'auteur.
- `notes/` : mes idées à moi, une idée par fichier, dont mes méthodes pédagogiques. On y **digère** : transformer la matière en sa propre substance, c'est ma voix.

Sélectionner ce qu'on catalogue n'est pas distiller.

### A, Automatisation (`4.automatisations/`)

L'outillage opérationnel, le « comment » : ce qui permet à l'agent de travailler. Les skills vivent dans `4.automatisations/skills/`, une par sous-dossier afin de pouvoir être lues par n'importe quel LLM.

### R, Recherches (`2.recherches/`)

Les sujets que j'explore, encore en cours, un dossier par sujet. On y compile et on y lit, on n'y produit pas encore.

### P, Productions (`5.productions/`)

Mes travaux orientés action, répartis en deux sous-dossiers, chacun avec son propre `AGENTS.md` :

- `5.productions/cours/` : les séquences pédagogiques que je produis.
- `5.productions/vibe_coding/` : les petites applications ou automatisations que je construis avec l'IA.

### E, Editions (`6.editions/`)

Ce que je partage ou publie : ma pensée mise en forme pour un public (collègues, élèves, lecteurs).

### D, Dépôt (`1.depot/`)

Ma boîte aux lettres : ce qui entre et attend d'être trié. Zone de transit, jamais source de vérité : une matière n'y reste pas, elle part vers un autre bloc ou disparaît. `1.depot/tmp/` reçoit les fichiers temporaires (téléchargements, transcriptions en cours).

### Le cycle

Une matière entre par le **Dépôt**, est travaillée en **Recherches** (lecture) ou en **Productions** (action), rejoint la **Connaissance** quand elle mûrit (digérée dans `notes/`, ou rangée intacte dans `bibliotheque/` quand c'est une source externe), et passe en **Editions** quand elle se partage. Le tout est outillé par l'**Automatisation**.

## Exploration de dossiers (règle stricte)

Quand on te demande d'explorer, d'analyser ou de travailler sur un dossier entier, ou quand comprendre un répertoire exigerait de lire plus de trois fichiers :

- Ne lis pas tous les fichiers un par un dans la conversation principale.
- Si ton moteur dispose de sous-agents, confie l'exploration à l'un d'eux, avec cette mission : cartographier l'architecture, repérer les fichiers essentiels et leur rôle, résumer le contenu des fichiers importants. N'agis ensuite qu'à partir de son compte rendu.
- Sinon, commence par lister l'arborescence sur deux ou trois niveaux, puis n'ouvre que les fichiers dont tu as besoin.

Avant de travailler dans un sous-dossier, lis son `AGENTS.md` s'il existe.

## Outillage

- **JOURNAL.md.** Mémoire opérationnelle de ce dossier, antéchronologique. Au démarrage d'une session, si le fichier existe, lis ses premières entrées pour retrouver le contexte ; ne charge pas le fichier entier.
- **Git.** Ce dossier est sous git. Pour sauvegarder, voir ce qui a changé ou revenir en arrière, passe par la skill `git`. À la fin de chaque tâche qui a modifié des fichiers, propose-moi un commit avec un message court en français. Ne crée jamais de commit sans que je le demande, n'efface jamais d'historique et n'envoie rien vers un serveur sans mon accord.
- **Validateur.** Un programme contrôle le nom des fichiers et des dossiers et l'en-tête des fichiers Markdown, sans rien modifier : `uv run 4.automatisations/skills/validateur/scripts/validateur.py [chemin]`. Passe par la skill `validateur` quand je le demande, et propose-le-moi après avoir créé ou renommé plusieurs fichiers. En plus de la convention de nommage de ce fichier, il admet les acronymes en capitales (`fiche_IA.md`), le préfixe `_` (`_sources/`) et les noms-dates (`2026-06-20.md`).

## Skills disponibles

Une skill est une procédure écrite dans un fichier `SKILL.md`, rangée dans son propre dossier sous `4.automatisations/skills/`. Quand ma demande correspond au déclencheur de l'une des skills listées ci-dessous, ouvre son `SKILL.md` et suis-le.

- `4.automatisations/skills/bono/` : passe une séquence pédagogique au crible des six chapeaux d'Edward de Bono, avec un regard extérieur, puis propose de la retoucher. Se déclenche par « analyse cette séquence », « passe cette séquence aux six chapeaux », « qu'est-ce qui cloche dans cette séquence ? » ou `/bono [fichier]`.
- `4.automatisations/skills/conception_numerique/` : conçoit un petit outil ou une petite appli avant de la vibe-coder, du besoin au plan d'exécution (`docs/IDEA.md`, `PLAN.md`, `AGENTS.md` dans `5.productions/vibe_coding/<projet>/`), avec un avis de nécessité qui peut conclure qu'aucune app n'est utile. Se déclenche par « conception numérique : <besoin> » ou `/conception_numerique <besoin>`, ou quand je veux concevoir un outil numérique à partir d'un besoin.
- `4.automatisations/skills/creation_agents_md/` : écrit l'`AGENTS.md` court d'un sous-dossier qui a ses propres règles, ou vérifie un `AGENTS.md` existant contre le contenu réel du dossier. Se déclenche par « crée l'AGENTS.md de ce dossier », « ce dossier a besoin d'un AGENTS.md », « vérifie cet AGENTS.md », « mon AGENTS.md est-il à jour ? » ou `/creation_agents_md [dossier]`.
- `4.automatisations/skills/creer_skill/` : crée une skill dans `4.automatisations/skills/` à partir d'une procédure répétée et l'inscrit ici, ou vérifie une skill qui se déclenche mal. Se déclenche par « crée une skill », « fais-moi une skill pour... », « transforme cette méthode en skill », « vérifie ma skill », « ma skill ne se déclenche pas » ou `/creer_skill [intention ou dossier]`.
- `4.automatisations/skills/daily/` : fait le point en début de séance (où j'en étais, ce qui attend, trois choses au plus par lesquelles commencer), sans écrire de fichier. Se déclenche par « fais le point », « où j'en suis ? », « on reprend, par quoi je commence ? » ou `/daily`.
- `4.automatisations/skills/exploration_perso/` : m'accompagne dans la découverte d'un sujet nouveau par échanges courts où je reformule et j'applique, puis écrit la fiche de ce que j'ai compris dans `3.connaissances/`. Se déclenche par « je veux comprendre... », « aide-moi à explorer... », « fais-moi découvrir... », « je me forme à... » ou `/exploration_perso [sujet]` ; pas pour une question ponctuelle.
- `4.automatisations/skills/fiche/` : crée une fiche à en-tête dans `3.connaissances/` (mes mots dans `notes/`, la source d'un autre intacte dans `bibliotheque/`), ou ajoute l'en-tête à un fichier qui n'en a pas. Se déclenche par « fais-en une fiche », « fais une fiche sur... », « range cette source dans ma bibliothèque », « ajoute l'en-tête à ce fichier » ou `/fiche [sujet ou fichier]`.
- `4.automatisations/skills/git/` : sauvegarde le travail par des commits explicites, montre ce qui a changé, aide à revenir en arrière, écarte secrets et fichiers lourds ; copie en ligne seulement sur demande. Se déclenche par « sauvegarde mon travail », « enregistre mes changements », « qu'est-ce qui a changé ? », « reviens en arrière », « crée une copie en ligne », « récupère la dernière version » ou `/git`.
- `4.automatisations/skills/journaling/` : ajoute en tête de `JOURNAL.md` une entrée datée et compacte résumant la dernière production. Se déclenche uniquement sur demande explicite : « note ça dans mon journal », « journalise ce qu'on vient de faire », « mémorise ça dans le journal », ou `/journaling`.
- `4.automatisations/skills/propose_sequence/` : propose une courte séquence pédagogique (2 à 4 activités en progression) sur un sujet, à partir de `IDENTITE.md` et `PERSONA.md`. Se déclenche par « propose-moi une séquence sur... », « idée de séquence pour... » ou `/propose_sequence [sujet]`.
- `4.automatisations/skills/scrollytelling_explainer/` : fabrique un explainer en page web à défilement (scrollytelling), des sources jusqu'à la page publiable, en dix portes menées avec moi. Se déclenche uniquement par `/scrollytelling_explainer` ou « utilise la skill scrollytelling_explainer » ; sur une demande voisine, la proposer et attendre.
  Adaptations à ce dossier, prioritaires sur son `SKILL.md` :
  - validateur : `uv run 4.automatisations/skills/validateur/scripts/validateur.py <chemin>`, et non `.claude/skills/...` ;
  - `4.automatisations/sous_agents/` n'existe pas : appliquer le repli prévu par la skill (relectures non restreintes, signalées à la livraison). Dès que ce dossier existe, signale-le-moi et propose de retirer cette ligne après avoir vérifié qu'il contient `relecteur_enfant`, `relecteur_eco`, `verificateur_corpus` et `relecteur_flaubert` ;
  - `canva`, `recherche_extra`, `retrofuturisme` et `retrofuturisme_site` sont absentes : ignorer ces renvois.
- `4.automatisations/skills/transcript/` : transcrit une vidéo (YouTube, autre plateforme via `video_download`) ou un fichier audio ou vidéo local en texte brut horodaté, puis si utile en Markdown à en-tête. Se déclenche par « transcris cette vidéo », « transcris cet enregistrement », « récupère le transcript », « extrais le texte de cette vidéo » ou `/transcript`.
- `4.automatisations/skills/validateur/` : contrôle par un programme, sans rien modifier, le nommage des fichiers et dossiers et l'en-tête des fichiers Markdown (dates comprises). Se déclenche par « passe le validateur », « vérifie le nommage », « vérifie mes en-têtes », « mon dossier est-il en ordre ? » ou `/validateur [chemin]`.
- `4.automatisations/skills/video_download/` : télécharge une vidéo ou sa piste sonore (YouTube, Vimeo, Instagram, X...), donne ses informations, liste ses formats ou récupère ses sous-titres ; sert aussi `transcript`. Se déclenche par « télécharge cette vidéo », « récupère l'audio de cette vidéo », « donne-moi les infos de cette vidéo », « liste les formats » ou `/video_download`.
- `4.automatisations/skills/wrapup/` : clôt une séance en enchaînant une entrée dans `JOURNAL.md` et la sauvegarde git, journal compris. Se déclenche par « on clôture », « j'ai fini pour aujourd'hui », « termine la séance » ou `/wrapup` ; journal seul : `journaling`, sauvegarde seule : `git`.

**Intégrer une skill.** Quand je dépose dans `1.depot/` un dossier qui contient un `SKILL.md` et que je te demande de l'intégrer :

1. Déplace le dossier tel quel vers `4.automatisations/skills/`, sans réécrire ni modifier ses fichiers. Si une skill du même nom s'y trouve déjà, montre-moi ce qui diffère et demande-moi avant de la remplacer.
2. Inscris-la dans la liste ci-dessus, sous la forme « chemin du dossier : rôle en une phrase. Se déclenche par... », à partir de l'en-tête (`name`, `description`) de son `SKILL.md`.
3. Si son `SKILL.md` contient une section « Installation », suis-la.
4. Vérifie que le dossier n'est plus dans `1.depot/`, puis confirme-moi ce qui a été fait.

## Conventions

- **Tirets cadratins (—).** Ne pas en écrire : remplace par un point ou une virgule.
- **Pas de création de dossier sans demande explicite.** Pour un fichier, si le besoin n'est pas explicite, propose avant.
- **Nommage.** Fichiers et dossiers en minuscules, mots séparés par des underscores (`_`), pas d'espaces, pas d'accents. Exceptions : les six dossiers numérotés de l'architecture, et les fichiers structurants en capitales (`AGENTS.md`, `CLAUDE.md`, `JOURNAL.md`, `IDENTITE.md`, `PERSONA.md`, `SKILL.md`, `IDEA.md`, `PLAN.md`).
- **En-tête des fiches.** Tout fichier Markdown de `3.connaissances/` commence par un en-tête (`type`, `description`, `date_created`, plus `source` et `author` quand la fiche vient d'un autre). Pour y créer ou y ranger un fichier, passe par la skill `fiche`. Pour y chercher, lis d'abord les en-têtes avant d'ouvrir les fichiers en entier.

## AGENTS.md = source de vérité

- Source de vérité unique de ce dossier. Toute IA qui y travaille lit `AGENTS.md` en premier.
- À chaque création ou modification, édite `AGENTS.md`, jamais un éventuel `CLAUDE.md` pont (qui se contente de `@AGENTS.md`).
- Nouveau dossier racine, ou changement de structure : mets à jour la section « Architecture CARPED ».
- Un sous-dossier qui a ses propres règles reçoit son `AGENTS.md` : passe par la skill `creation_agents_md`. Le parent n'en dit alors qu'une ligne, son chemin et son rôle.

## Économie de tokens, fichiers persistants

- Tout fichier persistant énonce la règle ou le fait au plus court qui le rend réutilisable hors contexte.
- Proscrire : narratif de session, historique des tentatives, inventaire exhaustif, intro ou conclusion qui ne portent pas d'information.

## Les mémoires vivent le plus près possible de ce qu'elles concernent

Avant de créer un fichier pour enregistrer une mémoire, vérifie si tu peux l'inscrire plus près de ce qu'elle concerne, dans un fichier déjà présent (`JOURNAL.md`, `AGENTS.md`). Si rien n'existe, tu gardes la possibilité de créer un fichier.
