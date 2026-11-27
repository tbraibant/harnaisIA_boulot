# Vérifier le terrain avant de commencer

Tous les chemins de ressources sont relatifs au dossier qui contient SKILL.md. Repère ce dossier une fois, sans supposer son emplacement, le système d'exploitation ou les outils de l'auteur. Les sorties vont dans le chantier choisi, jamais dans les ressources de la skill.

## Capacités à repérer

- **Lire les sources** : documents joints ou accès aux fichiers. Si un PDF ne se lit pas, utiliser un extracteur présent ou demander son texte. Signaler les pages illisibles. Une adresse web seule ne vaut pas texte consulté.
- **Écrire les documents** : fichiers si possible ; sinon rendre leur contenu avec leurs noms pour enregistrement par l'auteur. Ne pas prétendre les avoir enregistrés.
- **Prévisualiser** : navigateur intégré ou navigateur de l'auteur. Sans contrôle du navigateur, demander ses observations après chaque séquence.
- **Déléguer** : les rôles de relecture sont déclarés dans `4.automatisations/sous_agents/` ; vérifier qu'ils figurent parmi les agents de l'hôte. Si l'un manque, ou sans délégation possible, appliquer la règle du Principe de `SKILL.md`.
- **Fabriquer les médias** : privilégier les outils déjà accessibles. Identifier leurs capacités sans figer un nom de connecteur. Si la génération manque, suivre le parcours de raccordement ci-dessous. Les schémas SVG, animations CSS et médias fournis restent des choix créatifs possibles ; ils ne remplacent pas sans accord les images ou vidéos demandées.

## Dans ce harnais

Ce que l'amorçage trouve déjà en place dans ce vault. Ces raccourcis ne dispensent ni du diagnostic ni du test d'un premier média : un connecteur présent hier peut être déconnecté aujourd'hui.

- **Chantier** : `5.productions/explainers/<sujet>/`, sur accord de l'auteur. Les sources restent où elles sont, dans `2.recherches/` ou dans le `_sources/` du chantier.
- **Images** : la skill `canva` d'abord, qui pilote un générateur déjà connecté ; Higgsfield ou KIE ensuite, selon le parcours de la section 3.
- **Aperçu, portes 9 et 10** : l'automatisation de navigateur disponible sur l'hôte, pour ouvrir la page et contrôler ce qui se compte. L'œil de l'auteur reste seul juge du mouvement.
- **Relecteurs** : les rôles déclarés dans `4.automatisations/sous_agents/`.
- **Détourage** : `uv` est installé ; lancer `uv run assets/detourer.py` depuis le dossier de la skill, sans chemin absolu écrit en dur.
- **Publication** : sur demande explicite seulement, dans l'hébergement que l'auteur désigne.
- **Contrôle de forme** : le validateur du vault, à la fin de chaque porte qui écrit un `.md` (section « Clôture de chaque porte » de `SKILL.md`).

## Amorçage accompagné : rendre les capacités manquantes utilisables

Si l'utilisateur demande seulement d'explorer ou d'installer la skill, commencer ici et ne pas lancer les dix portes. Expliquer ce qu'elle produit, vérifier les ressources embarquées, puis établir avec lui ce qui manque pour son projet. La skill porte la méthode d'installation ; elle ne porte ni les comptes personnels, ni les crédits, ni les droits d'accès à un service.

### 1. Identifier le terrain réel

Examiner les outils effectivement exposés à l'agent. Demander seulement ce qui ne peut pas être observé : application et mode utilisés, système, emplacement autorisé pour le projet, services déjà payés, besoin d'illustrations, de vidéos générées ou d'animations de schémas. Le nom « Claude » ne suffit pas pour déduire l'accès aux fichiers, au terminal, aux connecteurs ou à la génération. Un abonnement de conversation ne prouve pas un accès API.

Présenter un état bref, capacité par capacité : disponible et testée, visible mais non testée, à connecter, ou impossible dans cet environnement. Séparer lecture web et collecte de sources, génération d'images, modification d'images avec référence, génération vidéo, animation par code, récupération des fichiers et prévisualisation. Un connecteur de collecte n'est pas automatiquement un générateur de médias. Vérifier les opérations offertes par chaque outil, pas son nom. Si le nom donné par l'utilisateur est ambigu, demander son lien avant de choisir une intégration.

### 2. Installer le chantier au bon endroit

Distinguer le dossier de la compétence, qui garde ses ressources, du dossier de production choisi par l'auteur. Aucun emplacement universel n'est imposé. Si l'application exige un répertoire d'installation de skills, consulter sa documentation officielle pour le mode et la version utilisés avant de donner un chemin. Vérifier que l'agent peut réellement lire SKILL.md et ses références après installation.

Dans le chantier autorisé, vérifier lecture et écriture avec un petit fichier temporaire, puis le supprimer. Si un accès est refusé, expliquer précisément le dossier à autoriser ou proposer un emplacement accessible. Préparer les dossiers de médias au moment où ils deviennent nécessaires, par exemple `site/medias/`. Ne jamais supposer que le navigateur ou un service distant peut lire un chemin local.

### 3. Choisir et raccorder un outil de médias

Privilégier un outil déjà accessible et adapté au rendu choisi. S'il manque, proposer au plus deux solutions vérifiées dans leur documentation officielle, avec leurs capacités, les gestes demandés à l'utilisateur et le coût connu ou encore à vérifier. Le parcours doit conduire à une action concrète, pas à « installez un connecteur ».

Trois voies possibles, dans cet ordre :

1. **Outil natif ou connecteur existant.** Vérifier ses fonctions et paramètres. Guider l'activation dans l'application réelle en s'appuyant sur sa documentation actuelle. Un connecteur annoncé par un fournisseur n'est pas nécessairement accepté par cette application.
2. **API depuis un environnement capable d'exécuter du code et d'accéder au réseau.** Lire la documentation officielle du fournisseur choisi. Préparer un petit adaptateur dans le chantier, avec dépendances déclarées, configuration sans secret et commande d'utilisation. Il doit soumettre la demande, suivre son état jusqu'au succès ou à l'échec avec une durée limite, récupérer le média, l'enregistrer et expliquer les erreurs. Après une expiration, retrouver l'identifiant de tâche avant de renvoyer une génération potentiellement facturée. Réutiliser un outil officiel approprié s'il existe. Ne pas inventer d'URL d'API ni de paramètre.
3. **Service utilisé par l'auteur dans son navigateur.** Si aucun raccordement automatique n'est possible, fournir le prompt prêt à copier, les références nécessaires, les réglages et le nom du fichier attendu. L'auteur génère puis joint ou enregistre le résultat ; l'agent vérifie et intègre ce fichier. Signaler explicitement que cette voie exige une intervention à chaque génération.

**Higgsfield en première option si aucun générateur adapté n’est déjà disponible.** La [page officielle de connexion](https://higgsfield.ai/mcp) propose les entrées Claude et ChatGPT. Pour Claude, son [guide de connexion](https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent) indique un connecteur personnalisé vers `https://mcp.higgsfield.ai/mcp`, puis une connexion au compte. Pour ChatGPT, suivre le bouton d’installation du plugin officiel depuis la page Higgsfield. Vérifier la disponibilité dans l’application réelle et guider l’autorisation. Commencer par lire le solde ou les générations récentes avec un véritable appel d’outil, puis tester un média avec le budget autorisé. Vérifier les coûts actuels ; ne pas supposer la génération gratuite ou illimitée. Une référence jointe au chat n’est pas nécessairement transmise au générateur : employer son mécanisme de téléversement.

**KIE par API, en alternative.** Consulter la [documentation KIE](https://docs.kie.ai/market/quickstart) et son [guide agents](https://docs.kie.ai/ai-agent/overview). Cette voie demande un compte, une clé et un environnement d’exécution ; l’agent prépare l’adaptateur décrit ci-dessus. Ne pas demander à un utilisateur non technique d’inventer lui-même cette intégration.

Ces pistes ont été vérifiées le 2026-10-03. Relire les documentations au moment du choix : capacités, tarifs et modalités évoluent. Sans accès à la documentation, demander son contenu ou employer un outil déjà testé ; ne pas fabriquer une procédure plausible.

L'auteur effectue les connexions, consentements et achats qui exigent son compte. L'agent réalise les opérations techniques autorisées. Utiliser le stockage de secrets du client ou une variable d'environnement côté exécution ; jamais de clé dans le HTML livré, le document de travail, le ZIP, le chat ou un journal. Vérifier la présence d'un secret sans l'afficher. Si le service exige une référence distante, expliquer le transfert et utiliser un téléversement adapté ; un fichier local ou une URL inaccessible au service ne convient pas.

### 4. Prouver le raccordement avant de produire en série

Avant de figer un dispositif dépendant d'un outil, proposer un test minimal et annoncer son coût estimé ou son incertitude. Obtenir l'accord pour la dépense si elle n'est pas déjà autorisée. Ce test technique peut utiliser une scène fictive avant le script ; il ne commence pas la mise en scène du projet.

Pour les images : générer une image, la récupérer en fichier, vérifier qu'elle s'ouvre, ses dimensions et son rendu. Si le projet demande de garder un personnage, tester aussi une variation avec référence ; une image réussie ne prouve pas la cohérence d'une série. Pour la vidéo : tester un court clip dans le format prévu, récupérer le fichier, vérifier lecture, durée, résolution et intégration dans une page. Une réponse API ou un identifiant de tâche ne vaut pas média livré. Distinguer animation HTML et fichier vidéo exporté : l'une ne prouve pas la capacité à produire l'autre.

Si le budget ou l'accès interdit le test, marquer la capacité « non vérifiée ». Si elle est nécessaire au dispositif choisi, suspendre seulement la production concernée et proposer de terminer le raccordement, d'apporter le média ou de changer de dispositif avec l'accord de l'auteur. Ne jamais annoncer la chaîne prête alors qu'un média essentiel manque.

### 5. Garder une configuration que l'on peut reprendre

Dans `document_de_travail.md`, avant les dix portes, conserver une courte section « Environnement » : dossier de travail, outil par capacité, mode automatique ou manuel, documentation consultée et date, commande ou geste de lancement, nom de la variable de secret sans valeur, test effectué et fichier obtenu, limites et prochaine action si nécessaire. Sans accès en écriture, rendre cette section à enregistrer. En reprise, relire cet état et revérifier les accès ; il ne garantit pas qu'une connexion est encore valide.

L'auteur ne doit pas deviner les trous. Pour chacun, donner : ce qui manque, ce que l'agent prépare, le geste exact qui reste à l'auteur et le test qui prouvera que c'est réglé. Une fois la chaîne minimale réellement opérationnelle, revenir aux dix portes. Réévaluer les capacités aux portes 5 et 8 quand le dispositif et les médias deviennent précis.

## Voie minimale, sans installation

HTML, CSS, JavaScript et SVG suffisent pour une page pédagogique animée. Livrer des fichiers autonomes avec ressources relatives, polices système et données intégrées. Une scène peut changer de disposition et de couleur au défilement sans vidéo. Ouvrir le fichier HTML dans le navigateur de l'auteur.

Si la page a besoin d'un serveur local (chargement de données, modules), réutiliser celui de l'environnement. À défaut, proposer une version autonome ou un serveur déjà disponible. Ne pas installer une chaîne de développement entière pour ouvrir une page simple.

Le gabarit de choix ne fait aucun appel réseau. Il démontre trois palettes, deux mouvements, un réglage de durée, un choix de taille du texte et une fiche à copier. L'adapter à une scène du script ; les données de démonstration sont fictives.

## macOS, Windows et Linux

La méthode et le gabarit HTML ne dépendent pas d'un terminal. Les fichiers doivent être lus et écrits en UTF-8, avec des chemins relatifs. Pour toute commande, détecter le shell ; une commande Bash ne se colle pas automatiquement dans PowerShell. Citer les chemins avec espaces et ne pas imposer des commandes comme `open`, `cp` ou `rm`.

Pour le script Python facultatif, utiliser Python 3.11 ou plus. Sous macOS/Linux, vérifier `python3 --version` ; sous Windows, vérifier `py -3 --version` ou `python --version`. Choisir l'interpréteur réellement présent. Si `uv` existe, il peut fournir Python et les dépendances déclarées. Sinon proposer son installation depuis https://docs.astral.sh/uv/getting-started/installation/ ou Python depuis https://www.python.org/downloads/, sans installer sans accord.

La compatibilité est prévue par les chemins relatifs, Python et le navigateur standard. Un test sous un système ne vaut pas test sous les autres.

## Outil facultatif de détourage

`assets/detourer.py` utilise NumPy et OpenCV (version sans interface graphique). Leurs dépendances sont déclarées dans le script ; aucun secret ni service distant n'est requis. Le premier lancement par uv peut télécharger Python et ces paquets : l'annoncer. Une connexion est nécessaire si rien n'est en cache. Si le téléchargement échoue, le dire et proposer de garder les images entières ou de fournir des PNG transparents.

L'action : prendre une image à fond uni, écrire les variantes détourées dans un dossier de sortie dédié. Pour une planche, les figures doivent être sur une seule rangée et ne pas se chevaucher. Le programme repère les colonnes occupées ; il ne sépare pas des silhouettes qui se touchent. Vérifier le résultat visuellement.

Exemples lancés depuis le dossier de la skill, utilisables dans les shells courants avec uv ; `<chantier>` est le chemin du chantier, à adapter :

```text
uv run assets/detourer.py "<chantier>/moodboard/image.png" "<chantier>/moodboard/detoures" 1000
uv run assets/detourer.py "<chantier>/moodboard/planche.png" "<chantier>/moodboard/detoures" 1000 "personnage_1,personnage_2"
```

Chaque image produit deux fichiers, `<nom>_net.png` et `<nom>_ciseaux.png`.

Sans uv, installer les dépendances avec l'interpréteur choisi et l'accord de l'auteur : `python -m pip install numpy opencv-python-headless`, puis lancer le script avec ce même interpréteur. Sous Windows, cela peut être `py -3` ; sous macOS/Linux, `python3`. Ne pas présumer l'écriture possible dans un Python système ; préférer un environnement virtuel.

Le script crée le dossier de sortie désigné et remplace les PNG homonymes. Choisir un dossier dédié avant de le lancer. Ne pas lui passer les originaux comme sorties.

## Chaîne avancée, seulement si choisie

### Remotion : animations précises et clips pour le site

Remotion reste une option privilégiée pour les scènes explicatives animées : l’agent écrit une composition en React, règle les mouvements et les durées, puis exporte un clip à intégrer dans le site. Il peut combiner schémas, textes et médias générés. Ce rôle complète Higgsfield ou KIE.

L’usage local demande une installation : environnement JavaScript compatible, dépendances du projet et outils de rendu. Vérifier Node.js, le gestionnaire de paquets, le système et les prérequis actuels dans le [guide officiel](https://www.remotion.dev/docs). Réutiliser un projet existant si approprié ; sinon proposer un sous-dossier `animations/` dans le chantier autorisé. Depuis le dossier parent, le guide permet de créer le projet avec `npx create-video@latest` ; choisir ce sous-dossier dans l’assistant. Depuis le projet, installer les dépendances si nécessaire puis lancer le script de développement indiqué dans son package.json. Ne pas écraser un projet existant ni imposer une installation globale.

Les [skills officielles Remotion](https://www.remotion.dev/docs/ai/skills) peuvent accompagner le code : le guide indique `npx remotion skills add` depuis le projet. Vérifier leur installation dans l’agent utilisé. Elles ne remplacent ni les dépendances du projet ni le rendu. Consulter directement les documentations si l’application ne gère pas ces skills.

Créer une petite composition test, ouvrir le Studio, puis exporter un court MP4 avec la commande de rendu documentée pour la version retenue. Vérifier lecture et intégration dans une page, conserver sources et versions pour la reprise. Si un plugin Remotion déjà disponible prend en charge cet environnement, vérifier son fonctionnement avant d’installer en double. Sans exécution de code ni outil de rendu accessible, expliquer ce qui manque et proposer un environnement adapté ; ne pas annoncer un clip fabriqué après avoir seulement écrit son code.

**MCP : ne pas installer l’ancien serveur documentaire.** Au 2026-10-03, la [documentation officielle](https://www.remotion.dev/docs/ai/mcp) le marque comme obsolète et recommande les skills Remotion. Le [WebMCP du Studio](https://www.remotion.dev/docs/ai/webmcp) est une autre fonction : il permet à un agent compatible de piloter un Studio déjà démarré. Il ne dispense pas de préparer le projet et n’est pas un prérequis universel.

D3 et d’autres bibliothèques restent possibles selon le dispositif. Installer seulement ce que le projet retenu nécessite.

Pour l'hébergement, demander une destination et vérifier son accès. La skill livre une page publiable sans supposer un compte ni une publication automatique.
