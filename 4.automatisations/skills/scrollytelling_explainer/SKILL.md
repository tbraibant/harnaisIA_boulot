---
name: scrollytelling_explainer
description: Fabriquer un explainer en page web à défilement (scrollytelling), des sources jusqu'à la page publiable, en dix portes menées avec l'auteur. Déclenchement restreint à l'invocation explicite, /scrollytelling_explainer ou « utilise la skill scrollytelling_explainer ». Sur une demande voisine (présentation HTML, script vidéo, simple explication), proposer la skill et attendre.
---

# Scrollytelling explainer

## Déclencheur

La skill ne démarre que sur invocation explicite : `/scrollytelling_explainer` avec les sources, ou « utilise la skill scrollytelling_explainer ». Sur une demande voisine (une présentation HTML, un script vidéo, une simple explication), ne la lance pas : propose-la en une phrase et attends. Si l'hôte ne gère pas les commandes de skills, lis ce `SKILL.md` et suis la même méthode. Pour explorer la skill ou vérifier ce qu'elle peut produire dans l'environnement courant, suis le parcours de `references/environnement.md` sans ouvrir les dix portes.

## Principe

Un explainer prend un sujet complexe et donne à un lecteur profane et éduqué toutes les clés pour le comprendre. Ce qui le retient, c'est de comprendre, pas le spectacle ni l'incarnation d'un reportage.

La skill avance par **portes**. À chaque porte, le document de travail gagne une section, l'auteur et le modèle la discutent, et on peut revenir en arrière. Trois règles tiennent toute la méthode :

1. **Une porte est un questionnement, pas une validation.** La matière rassemblée ne contient pas le regard de l'auteur, et un « ça vous va ? » ne le fait pas sortir. Aux portes 2 à 6 et 8, pose d'abord trois ou quatre questions ouvertes sur ce que l'auteur voit du sujet, avant toute proposition. Ses réponses entrent dans le document de travail comme matière, au même titre que les sources. Banque de questions dans `references/questions_aux_portes.md` ; elle couvre aussi la porte 1, où les questions viennent après l'inventaire et non avant.
2. **Dix propositions aux portes créatives** (structure, dispositif, mise en scène). Deux ou trois, c'est le choix par défaut d'un modèle ; à dix commencent les idées qu'on n'aurait pas eues. Chaque proposition tient en un paragraphe qui dit ce que le lecteur regarde et ce que cela fait comprendre que le texte seul ne fait pas.
3. **L'écriture avant le code, jamais mélangés.** Le script est fini, relu et validé avant le code de mise en scène. Les petits tests techniques de raccordement des outils précèdent cette étape si nécessaire. C'est le point observé où les explainers échouent : quand on code un texte qui bouge encore, le code et le texte se dégradent ensemble.

Le modèle organise le travail avec les capacités disponibles. Les relectures vont à des rôles déclarés dans `4.automatisations/sous_agents/` : `relecteur_enfant`, `relecteur_eco`, `verificateur_corpus`, et `relecteur_flaubert` sur demande. Chacun y est privé des capacités qui fausseraient sa lecture, et cette privation est appliquée par l'hôte, pas promise par une consigne. Si un rôle manque sur l'hôte, un agent généraliste lit `4.automatisations/sous_agents/<nom>.md` comme mission et reçoit les mêmes capacités, pas davantage ; la livraison dit alors que la restriction n'était pas appliquée. Sans délégation possible, les mêmes rôles se suivent en passes séparées, jamais présentées comme indépendantes. Les rôles sans privation à garantir (documentaliste, développeur, lecteur profane) sont décrits dans `references/equipe_et_fabrication.md`.

## Ce que comprendre veut dire

Le lecteur a un budget d'attention, et le sujet le consomme déjà entièrement. Tout ce que la forme ajoute est pris sur ce qui lui reste pour comprendre. Elle vaut au séquencier, au script et dans la page ; les portes 6 et 7 la citent et ne la répètent pas.

- **Nomme les choses par leur nom, et explique le nom au passage.** Un LLM, c'est un grand modèle de langage, un programme qui prédit du texte. Un prompt, c'est l'instruction. Le lecteur sort avec les vrais mots, pas avec des mots d'image.
- **Explique le mécanisme, pas l'impression.** Non pas « le modèle s'est échappé de sa boîte », mais ce qu'était la boîte, ce à quoi le modèle avait accès, et ce qu'il en a fait. Le lecteur doit pouvoir se représenter ce qui s'est passé, pas seulement le trouver inquiétant. Une explication technique donnée en mots simples ramène aussi le sujet dans le réel, là où l'image le laisse flotter.
- **L'analogie est rare.** Elle n'est jamais le premier levier. Elle amorce un concept difficile et se rend au réel dans la même phrase : « c'est un peu comme une boîte, sauf que c'est un programme ». Elle ne remplace jamais l'explication.
- **Pose les concepts avant d'en avoir besoin.** Le dilemme du prisonnier avant de dire pourquoi personne ne s'arrête ; ce qu'est un modèle, un agent, un outil, avant de raconter un incident ; la gouvernance du nucléaire avant de parler de régulation. Un lecteur n'accroche le neuf qu'à ce qu'il tient déjà.
- **Une idée par phrase, le mot courant par défaut.** « Défend cet argument » plutôt que « tient cet argument ». Le mot savant entre quand la précision l'exige, et alors il est expliqué. Ce sont l'enchaînement des idées et les ponts entre elles qui font la qualité, pas l'élan d'une formule.
- **Le lecteur repart avec des concepts** qui lui serviront ailleurs que sur ce sujet. C'est le test de sortie : non seulement il a compris l'affaire, mais il a appris quelque chose de transférable.
- **L'image soutient le texte, elle ne le remplace pas.** Sans l'image, on comprend encore ; sans le texte, on ne comprend plus. Elle peut en montrer plus que le texte n'en dit, tous les chiffres quand le texte donne les principaux, jamais dire à sa place ce que le texte a omis.

## Ce que la skill exige au départ

Les sources fournies par l'auteur : dossier, documents joints ou texte collé. Si leur emplacement manque, demande-le. Dans ce vault, elles vivent le plus souvent dans un dossier de `2.recherches/` (une enquête de la skill `recherche_extra`, par exemple) ou dans le `_sources/` du chantier ; le champ `matiere` du document de travail pointe vers elles. Aucun classement ni métadonnée ne sont imposés. S'il n'y a pas de synthèse, l'inventaire de la porte 1 en tient lieu. Pour un PDF, utilise un lecteur ou convertisseur accessible ; si le texte est inexploitable, demande une version lisible et signale la limite.

**Amorçage obligatoire.** Suis le parcours de raccordement de `references/environnement.md` : diagnostiquer les capacités réelles, préparer les outils manquants avec l'auteur, vérifier un premier média et conserver les instructions de reprise. Une demande d'exploration ou d'installation de la skill s'arrête à cet accompagnement, sans lancer la rédaction. Les images et vidéos demandées font partie du résultat attendu : ne pas les remplacer par une version simplifiée sans accord. Un accès à un service n'est déclaré opérationnel qu'après récupération et vérification d'un fichier test.

Avant de travailler, lis `references/environnement.md` : repère les accès aux fichiers, au code, à l'aperçu et aux relecteurs. Les sept premières portes peuvent se faire par conversation. Pour fabriquer une page, il faut pouvoir produire ses fichiers et l'ouvrir dans un navigateur. Si une capacité manque, explique comment continuer ou quel outil ajouter, sans prétendre l'avoir utilisée.

La recherche documentaire complémentaire est décidée avec l'auteur. Quand la matière manque, dresse une liste de recherches à faire ; l'auteur apporte les sources ou autorise une recherche avec les outils disponibles. La documentation technique d'un outil choisi peut être consultée pour sa mise en œuvre. Aucune autre skill n'est nécessaire ; sur décision de l'auteur, la liste de recherches peut toutefois nourrir un Complément de la skill `recherche_extra`.

## Le chantier

Travaille dans le dossier choisi par l'auteur. S'il n'a pas donné de destination, propose `5.productions/explainers/<sujet>/`, le sujet en minuscules et en underscore, et attends son accord pour le créer. Ne réorganise pas ses autres dossiers. Les chemins `references/` et `assets/` de cette méthode sont relatifs au dossier de la skill ; les fichiers de production ci-dessous sont relatifs au chantier. Crée-les seulement quand leur porte en a besoin :

```
5.productions/explainers/<sujet>/
├── AGENTS.md                 ← rôle du chantier, question traitée, renvoi au document de travail
├── document_de_travail.md    ← ce qui a été retenu, porte par porte (gabarit : assets/document_de_travail.md)
├── sequencier.md             ← porte 6, l'ossature puis les séquences
├── script.md                 ← porte 7, le texte lu seul, entrée des relecteurs
├── montage.md                ← porte 8, le texte avec l'image en face, entrée des développeurs
├── liste_de_recherches.md    ← si la matière manque
├── charte_graphique.md       ← porte 8, la charte d'une page issue de l'atelier de direction artistique
├── moodboard/                ← porte 8, les pages de choix et leurs essais
└── site/                     ← portes 9 et 10, prototype puis page complète
```

À la première création de `5.productions/explainers/`, donne à ce dossier un `AGENTS.md` (son rôle, puis une ligne par chantier) et déclare-le dans `5.productions/AGENTS.md`. Chaque chantier reçoit ensuite son propre `AGENTS.md`, court. Son `JOURNAL.md` vient de la skill `wrapup` : il garde l'avancée des sessions, quand le document de travail garde ce qui est retenu porte par porte. Aucun des deux ne recopie l'autre.

Le document de travail porte des sections fixes, une par porte ; à l'intérieur, la forme est libre. **Il ne garde que ce qui a été retenu** : les réponses de l'auteur, les choix faits et leur raison, les décisions prises sur les rapports de relecture. Les dix propositions d'une porte créative se présentent dans la conversation ; quand l'auteur a choisi, les écartées disparaissent du document dans le même mouvement, et la porte n'est pas franchie tant que ce nettoyage n'est pas fait. Un rapport de relecture n'y laisse que les décisions.

Raison : ce qui reste écrit continue d'agir. Les options rejetées, gardées à côté du choix retenu, se relisent comme des consignes contradictoires et dégradent le travail du modèle ; et un document que l'auteur ne peut plus relire cache ses propres erreurs (23 000 mots, le 17 septembre 2026). Un aller-retour se note en une ligne. Le séquencier, le script et le montage vivent chacun dans leur fichier, parce qu'ils se relisent d'un trait et se donnent entiers aux relecteurs. Aucun des trois n'est un tableau (`references/formats.md`).

Le gabarit `assets/document_de_travail.md` explique le rôle des fichiers. Ses métadonnées suivent la convention du vault : `date_created` au format ISO, renseignée à la création. En reprise, lis le document de travail et repars de la dernière porte franchie.

## Les dix portes

### Porte 1. L'inventaire de la matière

Lis tout. Produis un tour d'horizon **rédigé** en deux temps : une synthèse d'ensemble (de quoi parle le sujet, comment il se définit, ce qu'on en sait d'après les sources), puis la cartographie des champs qu'il recouvre (sous-thèmes, types, problèmes posés, questions ouvertes), chacun en quelques lignes. Ce n'est pas un classement par degré de certitude ; c'est « voilà ce que disent les sources et ce que couvre le sujet ». Note en fin de section ce qui semble manquer.

Porte : présente l'inventaire, puis interroge l'auteur sur les points absents, flous ou à creuser, avec les questions de `references/questions_aux_portes.md`. Ses ajouts entrent dans la section.

### Porte 2. Comprendre pour un profane

Questionne l'auteur **avant** de construire : ce qui l'a frappé en premier, la question qu'il se pose que le dossier ne pose pas, ce que les gens croient savoir, ce qui sera le plus difficile à faire comprendre. Puis construis l'arbre de questions (Fragebaum) : les questions qu'un journaliste poserait à un expert, chacune ouvrant les suivantes comme les « pourquoi » d'un enfant, jusqu'à couvrir toutes les dimensions. Pour chaque branche, dis ce que la matière permet de répondre et ce qu'elle ne permet pas. Relis l'arbre avec l'auteur : qu'est-ce qui manque ?

### Porte 3. La question principale et sa réponse

Propose plusieurs questions candidates, celles que les gens se posent vraiment sur ce sujet. L'auteur en choisit une. Écris alors sa réponse **en une phrase**, appuyée sur la matière : un documentariste écrit sa fin d'abord. Si la matière ne permet pas de répondre, on change de question, pas de structure. Liste les sous-questions que la réponse exige.

### Porte 4. La structure narrative

Questionne l'auteur (ce qu'il veut que le lecteur ressente en premier, en dernier, ce qu'il refuse). Puis lis `references/structures_narratives_site.md` et propose **dix structures** testées sur la question retenue, un paragraphe chacune. Tranche aussi le pôle du format avec la section « Quand empiler et quand coller » : compter les états. Une douzaine d'images qui diffèrent d'un détail, empiler ; une table de trente états d'un même objet, coller ; la combinaison existe. Les exemples utiles sont inclus dans `references/exemples_et_fondements.md` ; leurs sites d'origine servent de références facultatives.

### Porte 5. Le dispositif

Avant de retenir un dispositif, vérifier la faisabilité des médias nécessaires avec le parcours de raccordement de `references/environnement.md`. Identifier les capacités qui restent à installer ou à tester.

Ce que le lecteur regarde d'un bout à l'autre : un personnage suivi, une enquête à documents, un objet unique qui change d'état, une visite guidée, une expérience de pensée. Questionne, puis **dix propositions**, un paragraphe chacune, avec ce que chacune exige (images, données, animation) et ce qu'elle fait comprendre que le texte seul ne fait pas. Lis les trois exemples embarqués dans `references/exemples_et_fondements.md` (Snow Fall, A Love Story, l'effet anniversaire). Leur consultation en ligne n'est pas un préalable.

**Le dispositif est un décor, pas une langue.** L'univers retenu donne l'image, l'ambiance, le graphisme ; il ne donne ni le vocabulaire ni la syntaxe du texte. Un personnage présente les pièces et pose les questions ; il ne parle pas comme un personnage de roman. Ne nomme jamais un modèle d'écriture dans une consigne, ni dans un prompt de sous-agent : « écris comme Adamsberg » a contaminé tout un séquencier, où l'explication a disparu sous le style (17 septembre 2026). Le statut du personnage (réel, composite, inventé) se note ici ; la page n'a pas à le dire.

### Porte 6. Le séquencier

**D'abord l'ossature, validée avant d'écrire.** Une ligne par séquence, groupée par fil : le concept qu'elle pose et ce qu'il permet de comprendre ensuite. Elle part de là où le lecteur est déjà (une idée reçue, une actualité, la première image qui lui vient) et finit par ce qu'il emporte. C'est l'escalier rendu visible : on voit d'un coup d'œil si un concept est convoqué avant d'avoir été posé. L'auteur la valide ou déplace une marche. Sauter cette étape coûte cher : un séquencier rédigé se refait entièrement pour un simple problème d'ordre (17 septembre 2026).

**Puis la prose**, séquence par séquence, dans `sequencier.md`, au format de `references/formats.md`. La doctrine de compréhension s'applique ici intégralement, elle ne se répète pas. Les citations sont traduites, l'original va en note de source au script. Ce que la skill sait expliquer de connaissance générale (ce qu'est un agent, un environnement de test, l'entraînement par récompense), elle l'explique elle-même, en le marquant pour le fact-check ; elle ne renvoie pas l'auteur à un tiers.

Puis va chercher dans la matière ce qui porte chaque séquence, et écris la ligne *Manque* là où elle ne porte pas. **Ce que le corpus ne dit pas ne s'écrit jamais au négatif** : des sources muettes sur la réaction de l'Europe ne prouvent pas que l'Europe s'est tue, elles prouvent qu'on ne sait pas. Si le point est nécessaire à la compréhension, remonte-le à l'auteur avec une proposition (recherche ciblée, ou abandon du point) et inscris-le dans `liste_de_recherches.md`, rangée par usage : pour comprendre, pour prouver, pour illustrer. S'il ne l'est pas, laisse-le tomber sans en faire une ligne : un dossier n'a pas besoin de toutes ses pièces pour avancer.

Relecture obligatoire par deux rôles, en parallèle : `relecteur_enfant` (la phrase, puis les « pourquoi ») et `relecteur_eco` (l'architecture). Chacun reçoit le séquencier intégral et rien d'autre, sans consigne ajoutée : devant un plan, `relecteur_eco` se restreint de lui-même à son premier registre. Si un rôle manque ou si la délégation est impossible, la règle du Principe s'applique. Restitue leurs rapports mot pour mot, puis questionne l'auteur sur l'enchaînement et sur ce qu'il ajouterait.

### Porte 7. Le script

Le texte lu, et rien d'autre, dans `script.md` : un intertitre par séquence, le texte en paragraphes, les sources en fin de séquence. Ni image ni animation ici, elles viennent à la porte 8 ; le texte doit porter toute la compréhension à lui seul, et il ne se relit d'un trait que s'il est seul. On écrit pour l'œil qui défile : des passages courts, des passages plus longs à intervalles réguliers.

**Demande la longueur visée avant d'écrire**, elle se discute et ne se devine pas. Puis resserre **avant** de figer le script, jamais après : le premier jet dépasse la cible d'un bon quart (3 850 mots pour 3 000, le 17 septembre 2026). Le premier outil de coupe n'est pas le retrait ligne à ligne, c'est la synthèse gestalt : devant un passage trop long, cherche l'idée simple qui rassemble l'ensemble, et souvent trois paragraphes tombent d'eux-mêmes. Mais faire court au prix de la compréhension est le pire des échanges. Une explication nécessaire garde sa place, il faut se donner le temps d'expliquer, et on coupe ailleurs.

Le script s'écrit **avec une recette de style, toujours** : c'est ce qui empêche la voix de retomber dans le registre moyen du modèle. Les recettes admises vivent dans `assets/recettes/`. Par défaut `recette_kurzgesagt.md`, retenue le 18 septembre 2026 après une comparaison à l'aveugle sur deux passages ; l'auteur peut en désigner une autre. Une recette hors du dossier n'est pas admise sans y avoir été copiée ; celles de `5.productions/ecriture_IA/recettes_de_style/` peuvent l'être sur demande de l'auteur. La recette donne le phrasé, la doctrine de compréhension garde la priorité sur elle : entre une belle formule et une phrase claire, la phrase claire.

Trois relectures séparées, en parallèle, chacune par son rôle. `relecteur_eco` (chaîne de raisons) et `relecteur_enfant` (la phrase, puis les « pourquoi ») reçoivent le script intégral et rien d'autre. `verificateur_corpus` reçoit le script intégral et le chemin des sources, et rend quatre listes : faux, à nuancer, pas sûr, bon. Une relecture de langue et de rythme par `relecteur_flaubert` s'ajoute sur demande de l'auteur. Les « pas sûr, hors corpus » peuvent passer à `verificateur_factuel`, qui cherche sur le web : cela vaut recherche documentaire, donc seulement sur décision de l'auteur. Cette porte est une porte de décision : présente les rapports mot pour mot, demande à l'auteur ce qu'il applique.

**Le script validé ici ne bouge plus**, sauf une fois, à la porte 8, quand l'image reprend ce qu'une phrase disait. Une correction de texte après la porte 9 repasse par cette porte.

### Porte 8. La mise en scène

Reprendre l’état de l’environnement : les outils requis par le style et les médias choisis doivent être raccordés et testés avant leur production. Si ce choix révèle un nouveau besoin, accompagner son installation selon `references/environnement.md`, puis tester.

Questionne l'auteur sur l'effet voulu, séquence par séquence, puis **dix scénarios de mise en scène**, un paragraphe chacun. Remotion est une option privilégiée pour les animations explicatives précises ; son installation et son test de rendu sont décrits dans `references/environnement.md`. Pour les médias générés, partir de l'outil déjà connecté (dans ce vault, la skill `canva`, voir « Dans ce harnais » dans `references/environnement.md`) ; à défaut, proposer Higgsfield puis KIE par API. Tous les moyens sont ouverts : motion design Remotion, animation CSS ou JavaScript, graphiques, images et vidéos générées avec un service disponible, ou médias fournis par l'auteur, photos, sons. Par défaut, **le défilement déclenche l'animation, il ne la pilote pas** : chaque étiquette de texte lance un segment de clip qui tient ensuite sa dernière image. Une animation liée image par image à la position doit être juste à toutes les positions et dans les deux sens ; elle se réserve à une scène où le lecteur doit vraiment tenir l'horloge, et se décide avec l'auteur.

Le refus explicite : une page plate qui ressemble à une présentation de diapositives. La paresse du modèle est le risque nommé de cette porte. Utilise ce que le code permet aujourd'hui, pas le minimum qui marche.

**L'atelier de direction artistique, par tours de choix.** Avant `montage.md` et avant tout prototype, l'auteur choisit le style à l'œil : montrer d'abord, demander ensuite. Fabrique une page de choix (modèle : `assets/page_de_choix_exemple.html`) qui joue **une même scène du script** dans plusieurs variantes, une variable à la fois : l'univers graphique, les personnages, le type de mouvement, la façon dont le texte s'imbrique dans le défilement, les intertitres, le traitement des textes longs. Une barre de réglages combine les variantes sous les yeux de l'auteur, et une fiche de choix en bas de page rassemble ses décisions en un texte à coller dans la conversation. Deux ou trois tours, chacun figeant les choix du précédent. Propose toujours au moins un contre-style à côté de celui que l'auteur a décrit. La charte rétrofuturisme de l'auteur (skills `retrofuturisme` et `retrofuturisme_site`) entre au premier tour comme une variante parmi les autres, jamais comme défaut imposé : ailleurs dans le vault les visuels en héritent, ici le style se choisit à l'œil, face à un contre-style. L'atelier aboutit à une **charte d'une page** (`charte_graphique.md` dans le chantier) : le style en une phrase, les règles, la palette, la typographie, le traitement du texte à l'écran, la fabrication des personnages. La charte et `montage.md` sont les deux seules références des développeurs.

**La carte de relief, validée avant `montage.md`.** Une ligne par séquence, pour la page entière : le régime de mise en page (image plein écran, colonne, image large), ce que le lecteur y fait (lit, compare, agit) et l'objet qui tient l'écran, avec la séquence où il entre et celle où il sort. Format dans `references/formats.md`. Tu la tires toi-même du script figé (où le lecteur agit) et des scénarios retenus (quel objet tient l'écran) ; tu ne la demandes pas à l'auteur, tu la lui montres. Elle se lit d'un coup d'œil, comme l'ossature de la porte 6 : une suite de lignes au même régime est une plaine. La production avance séquence par séquence et reconduit la disposition de la précédente ; sans carte, personne ne regarde la page entière (12 octobre 2026 : quatorze étapes de suite dans la même disposition, relevées par un lecteur).

Deux règles pour la tracer. L'image prend la largeur là où trois conditions tiennent : le lecteur n'a rien à faire de ses mains, l'objet qui tenait l'écran est sorti, l'image est large par nature. Là où il agit, la disposition ne bouge pas, il doit retrouver la commande au même endroit. Un changement de côté se pose sur une frontière du récit, là où l'objet qui tenait l'écran sort pour de bon ; ailleurs, il décore.

Une fois les scénarios et la charte tranchés, écris `montage.md` (format dans `references/formats.md`) : un bloc par pas de défilement, le texte du script puis ce que le lecteur voit en face, décrit avec assez de mots pour qu'on le voie en lisant. C'est le seul document que reçoivent les développeurs, et il remplace le cahier de mise en scène.

L'image soutient le texte, elle ne le remplace pas (doctrine de compréhension). D'où la seule fenêtre où le texte peut encore bouger, et elle se referme ici : quand l'image reprend exactement ce qu'une phrase disait, coupe cette phrase **dans `script.md`**, puis refige, puis monte. Jamais l'inverse, une retouche faite dans `montage.md` ferait diverger les deux fichiers. Le montage fini, relis-le en entier : il doit faire comprendre la même chose que le script seul. S'il en fait comprendre moins, une coupe est allée trop loin et le texte revient.

### Porte 9. Le prototype

Deux épreuves, dans `site/`. Ordinateur seul et un seul thème par défaut ; toute autre cible (téléphone, thème sombre) sur demande de l'auteur.

1. **Le test de durée.** Une vingtaine de pas enchaînés avec leur vrai texte et des scènes sommaires dans le style de la charte. Un dispositif, un style ou un rythme ne se jugent pas sur un fragment : c'est sur la longueur qu'ils fatiguent ou qu'ils tiennent. L'auteur le parcourt et dit ce qui pèse.
2. **La séquence pilote.** Une séquence courte du montage, à qualité finale, qui contient un intertitre, une pièce citée et un mécanisme. Elle suit la boucle de la porte 10, valide la chaîne de fabrication et **mesure le coût réel d'une séquence** (temps, crédits). L'auteur fixe le périmètre et le calendrier de la production à partir de cette mesure.

Test de compréhension : un agent profane lit la portion et dit s'il suit. Un échec renvoie à la porte 8 ou 7.

### Porte 10. La production

**Séquence par séquence, dans l'ordre du montage**, jamais la page entière d'un trait. La page grandit et reste consultable à tout moment. Pour chaque séquence :

1. Propose à l'auteur, en une dizaine de lignes, ce que chaque pas montrera, avec les simplifications et le découpage du texte en étiquettes. Il valide ou corrige.
2. Développe. Un composant du kit se fabrique quand une séquence en a besoin pour la première fois.
3. Contrôle par programme ce qui se compte : texte identique au script, durées, éléments dans le cadre, liens de sources valides. Une image fixe de fin par clip, pas davantage. Aucune carte sous une image quand la scène change de largeur ou de côté : mesure à l'instant où le pas se déclenche, pas une fois le pas centré (12 octobre 2026 : trois chevauchements manqués pour avoir mesuré trop tard).
4. L'auteur juge à l'œil ce qui bouge, le mouvement, le rythme, l'humour, la lisibilité, les enchaînements, et le texte de la séquence. Un modèle ne voit pas le mouvement, il lit des images fixes.
5. Deux tours de correction au plus. Au-delà, simplifie la scène. Puis fige la séquence et passe à la suivante.

Les corrections de texte se font au passage de la séquence, dans `script.md` puis `montage.md`, jamais dans le code ; la page se régénère. La dernière séquence figée : sources repassées dans la page (citations, liens, mentions), relecture finale des faits par `verificateur_corpus` sur le texte réellement livré dans la page, test de lecture complet, validation de l'auteur. Livre le dossier de la page avec ses médias et les instructions d'ouverture. La mise en ligne utilise l'hébergement choisi par l'auteur, sur sa demande explicite ; aucun compte ni dépôt de diffusion n'est présumé.

## Clôture de chaque porte

À la fin de chaque porte qui écrit ou modifie un `.md` du chantier, et à la livraison, lance le contrôle mécanique depuis la racine du vault :

```bash
uv run .claude/skills/validateur/scripts/validateur.py 5.productions/explainers/<sujet>
```

Restitue son verdict, et n'annonce rien de conforme tant qu'il n'est pas au vert. Raison : celui qui a écrit un fichier est juge et partie sur sa conformité, un script qui ignore son intention ne l'est pas. Le contrôle couvre le nommage (underscore partout) et le front matter (`date_created` au format ISO). Il ne couvre ni la justesse du texte ni la qualité de la page, qui restent au jugement de l'auteur et des relecteurs.

## Interdits durs

- **Pas de réponse sans question posée d'abord** aux portes 2 à 6 et 8. Une porte franchie par « valider » a perdu le regard de l'auteur.
- **Pas de trou bouché par du vraisemblable, et pas d'affirmation tirée d'un silence du corpus.**
- **Pas de recherche documentaire complémentaire sans décision de l'auteur.** Elle liste les besoins ; les outils accessibles font le travail autorisé.
- **Pas de code de mise en scène avant le script validé** (les tests techniques de raccordement restent permis), pas de retouche de texte dans le code ni dans le montage.
- **Pas de tableau** dans le séquencier, le script ou le montage : un humain les lit mal, et c'est lui qui relit.
- **Pas de page qui ressemble à un diaporama.** Si la mise en scène n'utilise que des blocs de texte et des images fixes, revenir à la porte 8.
- **Pas de contrainte que l'auteur n'a pas demandée** : ni version téléphone, ni thème sombre, ni largeurs multiples.
- **Pas d'accumulation à l'écran.** Une scène à la fois, trois à cinq éléments ; la scène suivante remplace la précédente.
- **Pas de fiche de source.** Une source se donne par un lien direct et lisible vers son adresse.
- **Pas de campagne de captures d'écran** pour vérifier des animations, et pas d'essaim de développeurs.
- **Pas de séquence dont on ne sait pas quel concept elle pose** ni ce qu'elle permet de comprendre ensuite.
- **Pas de citation en anglais** dans le texte lu, pas de tirets cadratins.

## Ce que cette skill ne fait PAS

- Elle ne produit pas un explainer vidéo autonome.
- Elle ne remplace pas une enquête documentaire : elle part de sources et fait préciser les manques.
- Elle ne promet pas une vérification indépendante quand aucun relecteur séparé n'est disponible.
- Elle ne publie pas sans instruction explicite ni ne souscrit de service payant.

## Ressources

- `references/environnement.md` : capacités à détecter, raccourcis propres à ce harnais, macOS, Windows, Linux et solutions de repli.
- `references/exemples_et_fondements.md` : méthode de compréhension et exemples analysés ; à lire aux portes 4, 5 et 8.
- `references/structures_narratives_site.md` : bibliothèque de structures et choix entre images empilées et objet animé ; porte 4.
- `assets/document_de_travail.md` : gabarit, une section par porte.
- `assets/recettes/recette_kurzgesagt.md` : recette d'explication, porte 7.
- `assets/page_de_choix_exemple.html` : atelier visuel autonome à ouvrir dans un navigateur, porte 8.
- `assets/detourer.py` : outil facultatif de découpe et détourage, mode d'emploi dans `references/environnement.md`.
- `references/questions_aux_portes.md` : questions ouvertes pour faire émerger le regard de l'auteur, portes 1 à 6 et 8.
- `references/formats.md` : séquencier, script et montage.
- `references/equipe_et_fabrication.md` : rôles et fabrication.
- `4.automatisations/sous_agents/` : les rôles de relecture (`relecteur_enfant`, `relecteur_eco`, `verificateur_corpus`, `relecteur_flaubert`), déclarés hors de la skill, là où l'hôte fait respecter leurs privations.
