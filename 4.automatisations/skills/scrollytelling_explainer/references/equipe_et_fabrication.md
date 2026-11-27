# L'équipe et la fabrication

## Distribuer les rôles selon les moyens disponibles

Une délégation reçoit sa mission, les documents utiles, le résultat attendu et les limites. Elle ne suppose pas le contexte de la conversation principale. Choisir un modèle adapté parmi ceux disponibles, sans imposer une marque ni un identifiant.

- **Documentaliste, porte 1** : inventorier les sources et les manques. Si elles dépassent la capacité de lecture, les traiter par lots et conserver un index de couverture ; ne jamais prétendre avoir tout lu si un lot manque.
- **Relecteurs, portes 6 et 7** : les rôles `relecteur_enfant` et `relecteur_eco`, déclarés dans `4.automatisations/sous_agents/`, plus `relecteur_flaubert` sur demande de l'auteur à la porte 7. Chaque relecteur reçoit le texte intégral seul, sans les justifications du rédacteur ni consigne ajoutée. Si une limite de contexte l'empêche, faire d'abord une passe d'architecture sur le plan complet puis lire des sections avec leurs transitions ; signaler cette limite.
- **Direction artistique, porte 8** : échange entre l'agent principal et l'auteur, à partir de choix visibles. L'auteur tranche.
- **Développeur, portes 9 et 10** : un seul à la fois, avec la charte, les composants déjà présents et le bloc de montage concerné. Il ne réécrit pas le texte. Deux tours de correction au plus avant de simplifier la scène.
- **Lecteur profane, portes 9 et 10** : lit le texte rendu sans connaître les intentions de l'auteur et décrit où la compréhension s'arrête.

Documentaliste, développeur et lecteur profane restent des rôles génériques : aucune privation n'y est à garantir, un agent généraliste les tient. Les relecteurs et le vérificateur sont des rôles déclarés, parce que leur valeur tient à ce dont ils sont privés.

Si un rôle déclaré manque sur l'hôte, un agent généraliste lit son fichier dans `4.automatisations/sous_agents/` comme mission et reçoit les mêmes capacités ; la livraison dit que la restriction n'était pas appliquée. Sans délégation possible, mener ces mêmes lectures séparément et signaler que le contrôle est une auto-relecture, sans l'appeler indépendant. L'auteur peut aussi donner le texte et le fichier du rôle à une autre conversation.

## Vérifier les faits dans les sources

La vérification revient au rôle `verificateur_corpus`, déclaré dans `4.automatisations/sous_agents/`. Il reçoit le texte intégral et le chemin des sources du chantier, les ouvre lui-même, et rend quatre listes (faux, à nuancer, pas sûr, bon) en citant le texte et la source, puis les contradictions internes. Il n'a ni réseau ni exécution de commande : il ne peut pas compléter ce qu'il contrôle. Une source absente ou inaccessible conduit à « pas sûr ».

Les recherches que ses « pas sûr » appellent rejoignent la liste de recherches à discuter avec l'auteur. Sur sa décision seulement, les « pas sûr, hors corpus » peuvent passer à `verificateur_factuel`, qui cherche sur le web.

Cette vérification porte sur le script à la porte 7, puis sur le texte réellement livré à la porte 10.

## Fabriquer

Lire `environnement.md` avant de choisir la chaîne. Les exemples dans `exemples_et_fondements.md` et `structures_narratives_site.md` proposent des dispositifs, pas une liste de logiciels obligatoires.

- **Défilement** : le texte reste dans le HTML. Par défaut, une étape visible déclenche un changement d'état ou une animation qui se termine et garde son dernier état. `IntersectionObserver` peut suffire. Garder les gestes de défilement ordinaires et un texte lisible si l'animation échoue.
- **Atelier visuel** : `../assets/page_de_choix_exemple.html` fonctionne seul avec une scène SVG fictive. L'ouvrir, puis le remplacer par une scène du script. Il exporte les choix en texte à transmettre à l'agent.
- **Animation** : SVG, CSS et JavaScript constituent la voie minimale. Remotion est une option pour des clips précalculés, sous réserve des outils disponibles et du budget. Choisir selon ce que le mouvement aide à comprendre.
- **Graphiques** : partir de données vérifiées, nommer les axes et unités, rendre les valeurs lisibles. SVG suffit souvent ; une bibliothèque est facultative.
- **Images** : utiliser des médias de l'auteur, des formes dessinées ou un générateur accessible. Pour une planche générée, espacer les figures sur un fond uni. Le détourage facultatif est documenté dans `environnement.md` ; sa sortie se choisit par génération pour éviter les remplacements involontaires.
- **Contrôles** : comparer le texte livré au script, vérifier liens, débordements et séquences complètes. Utiliser l'automatisation du navigateur si elle existe ; sinon fournir à l'auteur les gestes à tester. Une image fixe contrôle la composition, pas le rythme d'une animation.
- **Mouvement réduit** : respecter le réglage du navigateur en montrant les états sans transition. Vérifier les contrastes et l'accès au texte. Les formats d'écran à tester sont convenus avec l'auteur.
- **Livraison** : fichiers de la page et médias, chemins relatifs, instructions d'ouverture et limites des contrôles réellement réalisés. Publication uniquement à la demande de l'auteur, dans l'hébergement qu'il a choisi.

Pour reprendre dans une nouvelle conversation, transmettre le document de travail, le script, le montage et la charte. Ne pas recréer des décisions déjà prises faute d'avoir lu ces pièces.
