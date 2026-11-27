---
title: Structures narratives pour l'explainer en page web
date_created: 2026-09-17
type: bibliotheque_de_structures
tags: [explainer, scrollytelling, site, structures_narratives, snow_fall, the_pudding, graphiques_empiles]
---

# Structures narratives pour l'explainer en page web

**Usage.** Bibliothèque autonome de structures pour une page pédagogique. Les observations proviennent de trois pages étudiées en septembre 2026 ; elles servent de pistes, pas de règles universelles. Les références et les enseignements nécessaires sont inclus dans `exemples_et_fondements.md`. Le `SKILL.md` et `formats.md` commandent la production : là où cette bibliothèque conseille d'écrire l'explainer « dans une table » (section B, *Le récit comme table d'états*), lire une liste d'états décrits un par un, jamais un tableau. Le séquencier et le montage restent rédigés.

**Corpus.** Trois pièces analysées : *Snow Fall* (New York Times, 2012, un reportage de 17 000 mots en six chapitres, la pièce fondatrice du format), *A Love Story* (The Pudding, 2026, un explainer de données de 1 900 mots en 38 étapes, à graphique collant) et *Are you more likely to die on your birthday?* (The Pudding, 2025, un explainer de méthode statistique de 1 845 mots en huit sections, à graphiques empilés, sans aucun élément épinglé ni aucune animation, vérifié). Le corpus couvre donc les deux pôles du format, le graphique collant (un même objet reste à l'écran et change d'état au défilement) et les graphiques empilés (des images distinctes se suivent dans la colonne). Les trois pièces sont présentées dans `exemples_et_fondements.md`. Trois pièces, dont une qui n'est pas un explainer : tout ce qui suit est une observation à confirmer, pas une règle. Marqueurs [M] pour la mesure, [I] pour la lecture.

**Ce que le support impose, et qui commande tout le reste [I].** Le lecteur tient l'horloge. Il peut s'arrêter sur un état, revenir, compter, relire. La page n'a donc pas besoin de tenir une question ouverte pour retenir : les trois pièces donnent l'issue d'emblée (Snow Fall annonce l'avalanche et les morts dès la première phrase ; Love Story annonce à l'étape 6 que quelque chose arrive ; l'effet anniversaire répond « Yes » dans son sous-titre et annonce « You will die » en 144 pixels) et déplacent la tension vers le comment et le pourquoi [M]. Le pôle empilé ajoute une nuance : quand rien n'est épinglé, le lecteur voit aussi deux états à la fois, et la page peut faire porter une comparaison par l'œil plutôt que par la mémoire [M, effet anniversaire]. En revanche, elle doit fournir à chaque arrêt quelque chose qui se comprend en s'arrêtant, sinon le lecteur survole : la plupart des lecteurs de Snow Fall ne l'ont pas lu, ils l'ont parcouru [M, temps de lecture rapportés].

---

## A. Structures globales, avec leur adaptation page

Chaque structure est définie par le sous-titre en italique qui suit son nom ; aucune autre bibliothèque n'est nécessaire pour les lire.

### La structure Hitchcock
_Annoncer la destination_

- **Observé** : Snow Fall donne l'issue dans sa première phrase et la tension vient de l'écart entre ce que le lecteur sait et ce que les personnages ignorent ; Love Story dit « something big is about to come their way » avant toute donnée ; l'effet anniversaire répond « Yes » à la question de son titre dès le sous-titre de partage, puis ouvre sur la seule certitude du sujet, « You will die », et annonce en 75 mots que d'autres études ont établi l'effet et qu'on va le refaire soi-même [M]. Dans cette dernière pièce, l'issue donnée change le contrat : le lecteur ne lit pas pour savoir si, mais pour vérifier comment [I].
- **Adaptation page** : c'est la structure dominante du support, là où la vidéo l'ignore. Donner l'issue coûte moins qu'on ne croit, parce que le lecteur qui tient l'horloge lit pour le mécanisme, pas pour le dénouement [I]. Ouvrir sur ce qu'on va comprendre, pas sur une énigme.

### Le Puzzle Gladwell
_L'anomalie comme moteur_

- **Observé** : Love Story, mais tardivement. L'anomalie n'est pas à l'ouverture (qui est un conte) : elle surgit à l'étape 22, quand les relations excellentes se révèlent renforcées par la pandémie, et elle remplace la question de départ [M]. L'effet anniversaire itère le puzzle : chacune des quatre sections « But… » s'ouvre sur une anomalie ou une objection (un pic presque aussi haut douze jours après l'anniversaire, le hasard, la saisonnalité) que la section résout avec un outil nouveau [M].
- **Adaptation page** : le puzzle n'ouvre pas la page, il la relance au milieu, et il peut relancer plusieurs fois. La page peut se permettre de commencer sans anomalie parce que l'issue annoncée retient déjà [I].

### L'Escalier de compréhension
_Transformation, pas addition_

- **Observé** : Love Story, sous sa forme visuelle pure. Un seul objet (la foule de 1 605 figurines) reste à l'écran 54 écrans durant et se transforme à chaque étape, par reclassement et recoloration, sans que le cadre change [M]. C'est le graphique collant, et c'est l'escalier.
- **Observé, pôle empilé** : l'effet anniversaire fait le même escalier sans moteur. Le diagramme des différences de jours est redessiné sept fois avec une seule différence à chaque fois (agrandi sur 40 jours, une barre colorée en plus, une autre année, 35 ans cumulés, agrandi encore), et les marches sont des images distinctes empilées dans la colonne [M]. Le gâteau dessiné au sommet du même axe est ce qui rend la constance de l'objet visible d'une marche à l'autre [M].
- **Adaptation page** : une marche est un état de l'objet, et le lecteur peut rester dessus. Le test de permutation s'applique à la table des états : les sept étapes de rencontre de Love Story (église, collègues, famille, amis, en ligne...) se permutent sans dommage, et c'est la portion la plus faible de la pièce [M]. Là où les états se permutent, c'est une liste, et la page le paie en survol. En empilé, l'escalier se paie en dessins (un par marche) mais deux marches consécutives restent visibles ensemble dans un écran de 900 pixels, ce que le graphique collant interdit [M, I].

### Le SCQA de Minto
_Situation, complication, question, réponse_

- **Observé** : Love Story, avec un habillage narratif. Situation (le conte et l'enquête de 2017, étapes 1 à 12), complication (la pandémie, 13 à 15), question en une étape de huit mots (16), réponse en deux temps avec retournement (17 à 28), explication (29 à 36) [M].
- **Observé, pôle empilé** : l'effet anniversaire pose sa question au dixième bloc, en gras, sous une ligne de 40 pixels « The question: » [M], puis n'a pas un SCQA mais quatre, enchaînés : chaque « But… » est une complication, la section est la réponse, et le chiffre du résultat (17 %, 6,9 %, 7,0 %) est révisé à chaque tour [M].
- **Adaptation page** : la question occupe une étape entière et l'objet se met en attente (la foule devient grise) [M]. La page peut matérialiser le Q du SCQA par un état vide, ce que la vidéo ne peut pas faire sans perdre le spectateur. En empilé, il n'y a pas d'objet à suspendre : la question est portée par la typographie (un mot seul à 40 pixels) et non par l'image [M, I].

### Le Zoom In / Zoom Out
_Entrer par le concret_

- **Observé** : Love Story ouvre sur une personne, Henry, six étapes et 113 mots, puis révèle à l'étape 7 qu'il est un point parmi 1 605 dans une enquête de Stanford ; la figurine unique recule, la foule arrive [M]. Snow Fall fait l'inverse : seize personnes, et un dispositif de vingt-trois fiches qui délègue leur identification à la page [M].
- **Observé, pôle empilé** : l'effet anniversaire entre aussi par trois individus (Gus, Gretchen, Randall, des noms inventés, trois différences de jours : 0, moins 9, plus 87) dessinés sur un axe avant que le même axe ne reçoive les 57 010 morts de l'an 2000 [M]. Les trois carrés nommés du premier croquis deviennent les barres du deuxième, sur le même axe de moins 182 à plus 182 [M].
- **Adaptation page** : l'individu doit appartenir à la donnée. Henry est une ligne du tableau, sa figurine garde la même silhouette dans tous les états, et le lecteur peut le retrouver dans chaque foule [M]. Un cas d'ouverture qui ne serait pas dans le nuage de points ne servirait que d'accroche ; ici il sert de repère jusqu'à la fin [I]. En empilé, le repère est l'axe, pas l'individu : Gus disparaît après deux images, mais l'axe qu'il a servi à installer reste identique sur sept graphiques [M, I].

### La Segmentation de Mayer
_Une brique à la fois_

- **Observé** : Love Story découpe en étapes de 18 mots en médiane, une chose par étape, visible à l'écran au moment où on la lit ; puis quatre essais de 300 mots tous les huit rangs, qui portent 62 % du texte, toutes les citations et tous les graphiques classiques [M]. Snow Fall segmente en six chapitres d'une dizaine d'écrans, à densité constante de 280 mots par écran [M].
- **Observé, pôle empilé** : l'effet anniversaire segmente en 100 blocs (74 paragraphes, 20 images, 5 formules, 1 citation) dans une liste, et en huit sections dont quatre s'ouvrent sur « But… » [M]. Un seul régime d'écriture, le paragraphe de 20 à 40 mots, 15 mots par phrase en médiane ; pas d'essai long, mais deux sections d'argument sans image (241 mots par 1 000 pixels contre 78 à 121 dans les sections dessinées) [M].
- **Adaptation page** : deux régimes à alterner à rythme fixe, la légende qui lit l'image et l'essai qui explique avec sources. Le scrollytelling seul perd la profondeur ; l'essai seul perd la vitesse [I]. Et sur mobile, la même table d'états, seule la densité change [M]. En empilé, l'alternance se fait entre sections avec images et sections sans, et la densité de mots par pixel la mesure [M, I].

### Le Gap de Loewenstein
_Creuser le manque avant de combler_

- **Observé** : la relance de Love Story est un état de l'objet autant qu'une phrase : « But what happened to everyone else since 2017? » et la foule grise [M]. Les fins de chapitre de Snow Fall relancent sans résumer : un rideau d'arbres, un appel radio sans réponse [M].
- **Observé, pôle empilé** : l'effet anniversaire ne relance jamais en fin de section, il conclut, et souvent en triomphe (« We did it, we found the birthday effect! ») ; la relance est le premier mot de la section suivante, « But… », seul sur sa ligne à 40 pixels, quatre fois [M].
- **Adaptation page** : le manque se montre. La page a un moyen que la vidéo n'a pas, suspendre l'objet dans un état incomplet et laisser le lecteur dessus. Sans objet à suspendre, le manque est déplacé du bas d'une unité au haut de la suivante, et il est typographique [M, I].

### La Nomination avant le mécanisme (Mayer)
_Une étiquette où accrocher les détails_

- **Observé** : inversée dans Snow Fall, qui explique un système critique (le manteau neigeux qui cède sous un grain de plus) sans jamais le nommer, en le logeant dans une image de fin de chapitre [M]. Love Story nomme peu et colore beaucoup : le mot « excellent » porte le rose des figurines [M]. L'effet anniversaire l'applique systématiquement : chaque notion est nommée en gras dans la phrase (« birthday effect », « sample size problem », « normal distribution », « one standard deviation », « null hypothesis », « z-score », « p-value »), puis expliquée par le paragraphe et le dessin qui suivent, puis, pour les formules, écrite en général avant d'être écrite avec les chiffres de la page [M]. Vingt-six groupes en gras, presque tous des noms de concept ou des résultats chiffrés [M].
- **Adaptation page** : le nom peut être remplacé par une couleur ou une forme tenue de bout en bout. La page a une légende permanente, ce qui dispense de nommer à chaque fois [I]. Pour un explainer de méthode, où ce sont les notions qu'il faut retenir, le nom en gras puis la formule générale puis la formule chiffrée est la séquence observée [M, I].

### L'Histoire comme preuve
_Remplacer l'argument par le cas_

- **Observé** : les essais de Love Story (la peste noire et la fin du servage, la Grande Dépression, citations de Coontz) ; le chapitre 1 de Snow Fall (la ligne de chemin de fer de 1900, l'avalanche de 1910) [M].
- **Adaptation page** : l'histoire va dans les passages d'essai, jamais dans les légendes. C'est le régime long qui la porte. Absente de l'effet anniversaire, qui n'a ni régime long ni histoire : la preuve y est le calcul refait, pas le cas passé [M, I].

### Le Fil rouge d'Anderson et les Trois pôles de Huxley
_Un seul objet d'un bout à l'autre ; le personnel, le factuel, le symbolique_

- **Observé** : un seul objet à l'écran d'un bout à l'autre (Love Story) ; pôle personnel par Henry puis par le « je » de l'auteur dans les deux derniers essais, pôle factuel par les 71 nombres concentrés sur un tiers de la page, pôle symbolique par la pâte à modeler et le mot « village » [M].
- **Observé, pôle empilé** : dans l'effet anniversaire, le fil rouge n'est pas un objet mais un chiffre, le taux d'excès de décès, révisé à chaque section (17 %, 6,9 %, 7,0 %) [M]. Pôle personnel par le « you » sceptique du lecteur (« maybe you are too? », « sighs coming from you ») plutôt que par un « je », pôle factuel par les 86 nombres, pôle symbolique par le fantôme et le titre « You will die » [M].
- **Adaptation page** : le « je » est possible, contrairement à la vidéo Kurzgesagt, mais il n'entre qu'à la fin, quand la page cesse de compter [M]. Un chiffre révisé peut tenir lieu d'objet unique quand la page n'a pas d'objet unique [I].

---

## B. Structures propres au support, sorties des analyses

### Le récit comme table d'états
_Une ligne, un état, un texte_

- **Observé** : Love Story tient dans un tableau de 38 lignes et dix colonnes (variable de regroupement, variable de couleur, figurine zoomée, décor, texte), et le défilement choisit la ligne [M]. Le format est celui d'une feuille de calcul exportée [I]. L'effet anniversaire tient dans une liste de 100 blocs typés (74 textes, 20 images, 5 formules, 1 citation), sans colonne d'état, et le défilement ne choisit rien [M] : c'est le format d'un document exporté, et la différence entre les deux pôles tient à cette structure de données, une table d'états d'un seul objet contre une liste d'images à un état chacune [I].
- **Pour fabriquer** : écrire l'explainer dans une table avant de l'écrire en code. Chaque ligne se relit, se permute, se teste seule. Une étape qui ne peut pas se décrire en une ligne d'état n'est pas une étape [I]. C'est aussi ce que The Pudding dit du format par touches : il force à découper la pensée en bouchées [M, source secondaire].

### L'issue donnée d'emblée
_La tension vers le pourquoi_

- **Observé** : dans les deux pièces et dans le sous-titre d'une troisième (voir Hitchcock ci-dessus) [M].
- **Ce que ça change** : la page peut expliquer tôt et une seule fois. Snow Fall met tout le matériel conceptuel dans son premier chapitre et n'explique plus ensuite [M]. Le lecteur qui connaît la fin accepte un chapitre d'explication ; celui qui l'attend le sauterait [I].

### La légende qui lit l'image
_Dix-huit mots, une chose visible_

- **Observé** : 32 étapes de Love Story sur 37 sont une, deux ou trois phrases qui disent ce qui est à l'écran, avec le mot clé coloré comme les figurines (24 balises de couleur) [M]. Snow Fall porte 66 balises dans son texte qui pilotent l'image [M].
- **Observé, pôle empilé** : l'effet anniversaire n'a ni légende sous les images ni balise qui pilote quoi que ce soit ; le paragraphe qui précède appelle l'image et celui qui suit la commente, le gras dans la phrase (26 groupes) est purement typographique, et le dessin porte lui-même ses chiffres écrits à la main [M]. En revanche, chaque image porte un texte alternatif de 40 à 55 mots qui la décrit entièrement, soit environ 800 mots, presque la moitié du texte visible [M].
- **Règle** : l'image écoute le texte, jamais l'inverse. La légende ne décrit pas le graphique, elle le lit à voix haute. Ce que le dispositif prend en charge (identification, dénombrement, légende), l'écriture n'a plus à le porter [I]. En empilé, le texte visible ne décrit pas l'image, mais le texte caché la décrit toute : c'est la seule des trois pièces qui reste complète sans écran [M, I].

### L'état de suspension
_Griser l'objet pour poser la question_

- **Observé** : Love Story, étape 16 : la foule entière devient grise, huit mots, une étape [M].
- **Fonction** : c'est la matérialisation du Q de Minto et du gap de Loewenstein en un seul geste. Le retour de la couleur à l'étape suivante est la réponse. Propre au support, parce que la vidéo ne peut pas laisser un écran en attente le temps que le spectateur veut [I]. Propre au pôle collant aussi : l'effet anniversaire, qui n'épingle rien, n'a pas d'état à suspendre et le remplace par la relance par le premier mot (voir plus bas) [M, I].

### Le chapitrage qui masque la longueur
_Dix écrans, six fois_

- **Observé** : Snow Fall affiche un chapitre à la fois, remonte en haut à chaque passage, et propose le suivant sans l'imposer ; le lecteur ne voit jamais la barre lui annoncer soixante écrans [M]. Love Story fait le choix inverse : une seule barre, 54 écrans visibles dès le départ [M].
- **Observé, pôle empilé** : l'effet anniversaire n'a ni chapitres ni barre trompeuse : 19 écrans, une seule page, et le mot « But… » à 40 pixels qui revient tous les deux à cinq écrans en guise de scansion [M].
- **Arbitrage** : le chapitrage pour un objet long à plusieurs unités, la barre unique pour un objet à motif unique. Les critiques du format (Nielsen Norman Group) mesurent une désorientation qui croît avec la longueur de la séquence à défilement modifié [M] : le chapitrage est une réponse à cette critique. En empilé, la question ne se pose pas, puisqu'il n'y a pas de défilement modifié ; à 19 écrans et 97 mots par écran, la page se parcourt comme un article [M, I].

### La chute qui retourne un mot
_Reprendre le mot de l'explication et le renverser_

- **Observé** : Love Story ferme sur « the village is still here », le village étant la communauté que les données disaient disparue ; Snow Fall ferme un chapitre sur une proche qui redonne au mort son surnom [M]. Dans Love Story, le « je » n'entre qu'à ce moment (12 occurrences sur les deux derniers essais, zéro avant) [M].
- **Contre-exemple** : l'effet anniversaire finit sur « So what have we learned? » et un résumé de 81 mots, sans reprendre ni « today » (« Probably not today ») ni le fantôme ni le « you » de l'accroche [M]. Après quatre objections, la fin n'en a plus et se contente d'une morale ; c'est la faiblesse relevée de la pièce [I].
- **Condition** : la chute ne tient que si elle reprend une idée de l'explication et la retourne. Sans cette reprise, le passage au « je » est un appendice [I].

### La fin en exploration libre
_Rendre l'outil au lecteur_

- **Observé** : la dernière étape de Love Story remplace la table par deux menus déroulants ; le même moteur devient un outil, sans code supplémentaire [M].
- **Fonction** : c'est une fin propre à la page. Le lecteur qui a suivi l'explication peut vérifier, poser sa propre question, retrouver Henry. La vidéo ne peut pas rendre l'outil [I]. Absente de l'effet anniversaire, qui n'a pas de moteur à rendre : le pôle empilé ne peut offrir que ses données et sa méthode, ce que la pièce fait en 73 mots [M, I].

### La réfutation en escalier
_Un résultat trop beau, puis quatre objections qui le révisent_

- **Observé** : l'effet anniversaire obtient son résultat en une section (17 % d'excès, « We did it ») puis ouvre quatre sections sur le mot « But… ». Chacune porte une objection (le hasard, la significativité, la saisonnalité, la cause), introduit l'outil qui y répond (écart-type, z-score et valeur p, grille des attendus, autres études) et révise le chiffre (6,9 %, z de 5, 7,0 %) [M].
- **Pour fabriquer** : c'est la forme naturelle d'un explainer de méthode, là où la table d'états est la forme naturelle d'un explainer de distribution. Le lecteur apprend chaque outil parce qu'il en a besoin pour sauver un résultat qu'il possède déjà. Propre à la page parce que chaque objection peut renvoyer au graphique précédent, encore visible ou à un coup de molette [I]. La contrainte : la dernière objection doit se fermer ; l'effet anniversaire la laisse ouverte (« pourquoi ») et finit sur un résumé, ce qui est sa faiblesse [M, I].

### Le lecteur comme sceptique
_Attribuer les objections à qui lit_

- **Observé** : « I was skeptical (maybe you are too?) » dans l'accroche, « (*sighs* coming from you) » à la quatrième relance, « Enhance! » adressé au lecteur avant d'agrandir un graphique ; 13 « you », dont 6 dans les 75 premiers mots, puis un « we » de travaux pratiques (67 occurrences) [M].
- **Fonction** : la structure par objections devient un dialogue sans dialogue, et la longueur devient avouable. Ni Snow Fall ni Love Story n'adressent le lecteur ; le procédé tient à l'auteur, mais il se marie au pôle empilé, où le lecteur tient tout le rythme [I].

### Le modèle réduit
_Un monde de 100 personnes et trois jours_

- **Observé** : pour expliquer la correction de saisonnalité, l'effet anniversaire invente un monde de 100 personnes et trois jours, le calcule entièrement sur trois croquis (table, grille, diagonale) et six paragraphes, jusqu'au chiffre attendu de 34 %, puis revient au réel en une phrase et un paragraphe, sans nouvelle image [M].
- **Pour fabriquer** : construire petit, calculer tout, agrandir d'un coup. La page s'y prête parce que la grille de neuf cases reste sous les yeux pendant que le texte la généralise ; en vidéo elle aurait disparu [I].

### La relance par le premier mot
_Conclure en bas, objecter en haut_

- **Observé** : les fins de section de l'effet anniversaire concluent, trois fois en triomphe ; la relance est le premier mot de la section suivante, « But… », seul sur sa ligne à 40 pixels, quatre fois, et c'est la seule scansion visuelle de la page [M].
- **Fonction** : c'est le remplaçant, en pôle empilé, de l'état de suspension du pôle collant. Sans objet à griser, le manque est porté par la typographie et par la place (le haut d'une section). Le triomphe qui précède est ce qui rend l'objection nécessaire [I].

### La comparaison par juxtaposition
_Deux états visibles dans le même écran_

- **Observé** : dans l'effet anniversaire, le graphique et sa version agrandie, ou deux années consécutives, sont souvent visibles ensemble dans un écran de 900 pixels (images de 312 pixels de haut séparées par un paragraphe) [M]. La différence d'une seule barre se voit sans transition ni mémoire.
- **Fonction** : c'est la propriété que le graphique collant n'a pas, puisqu'il montre un état à la fois et fait porter la comparaison par la transition. Pour une différence locale (une barre, une couleur, un tri), la juxtaposition est plus sûre ; pour une réorganisation d'ensemble (1 605 figurines qui changent de rang), seule la transformation tient [I]. C'est le critère de choix entre les deux pôles (voir plus bas).

### Le chiffre comme fil rouge
_Réviser le même nombre d'une section à l'autre_

- **Observé** : 17 % après le premier comptage, 6,9 % après 35 ans de données, 7,0 % après la correction de saisonnalité, chaque valeur en gras dans la phrase [M].
- **Fonction** : tient lieu d'objet unique quand la page n'en a pas. Le lecteur suit un nombre qui survit à des attaques, comme il suivait une figurine dans Love Story [I].

---

## C. Contre-structures relevées

- **La longueur à motif unique.** 48 000 pixels avec un seul objet : la foule finit par se ressembler, et sept états consécutifs de même forme se traversent sans être distingués [M]. La page doit alterner les régimes (légende, essai) ou changer d'objet.
- **Le survol.** Un objet trop long n'est pas lu, il est parcouru. Ne pas confondre la performance d'attention avec une lecture complète [I].
- **Le texte qui masque la donnée.** La boîte de texte de Love Story passe devant les lignes qu'elle commente [M].
- **Le défilement modifié sur du texte.** C'est le pire cas mesuré par le Nielsen Norman Group ; les deux pièces l'évitent en réservant l'animation aux images et en gardant le texte en défilement normal [M].
- **Le mouvement sans information.** Les cycles de marche permanents de Love Story ne portent rien et ne s'arrêtent jamais hors réglage système [M]. Toute animation doit répondre à « qu'est-ce que le lecteur comprend ici qu'il n'aurait pas compris avec une image fixe ? » [I]. L'effet anniversaire répond « rien » à cette question pour toute la page et n'anime rien, mesuré à zéro [M].
- **La répétition du même dessin.** Sept versions du même diagramme dans l'effet anniversaire, dont quatre en entier qui se ressemblent presque trait pour trait (2000, 1999, 2002, toutes les années) [M]. Le pôle empilé paie l'escalier en images, et quand la différence entre deux marches est trop petite pour être vue à la taille affichée, le lecteur les confond [I].
- **La fin sans image.** Les deux dernières sections de l'effet anniversaire n'ont aucune image et la page finit sur 1 300 pixels de texte gris [M]. Après seize croquis, l'absence se remarque et la chute n'a pas de forme [I].
- **La colonne qui ignore la largeur.** 640 pixels utiles sur 1 440, aucune image qui sorte de la colonne, alors qu'un diagramme de 365 barres en aurait besoin [M].

---

## D. Combinaisons observées

- **Explainer de données à objet unique** : issue donnée d'emblée + Zoom In sur un individu de la donnée + table d'états en Escalier + alternance légende/essai à rythme fixe + état de suspension pour la question + substitution du problème au milieu + chute qui retourne un mot + exploration libre (Love Story).
- **Récit long à unités** : Hitchcock (issue dès la première phrase) + explication tôt et une seule fois + chapitrage + fins de chapitre qui relancent + identification déléguée au dispositif (Snow Fall, qui est un reportage : à transposer avec prudence).
- **Explainer de méthode à graphiques empilés** : issue donnée d'emblée (sous-titre et titre) + lecteur comme sceptique + Zoom In par trois individus sur l'axe qui restera + réfutation en escalier avec le chiffre comme fil rouge + nomination en gras puis formule générale puis formule chiffrée + escalier de compréhension par redessin avec comparaison par juxtaposition + modèle réduit pour le mécanisme le plus dur + relance par le premier mot + fin en résumé, qui est la faiblesse (effet anniversaire).

Une seule architecture par page, un objet par escalier (ou un chiffre révisé quand il n'y a pas d'objet), et deux régimes de texte en pôle collant, un seul en pôle empilé [I].

---

## Quand choisir la page plutôt que la vidéo [I]

La page convient quand l'objet à comprendre est une distribution, une proportion, un état qu'il faut compter ou comparer, quand le lecteur doit pouvoir revenir sur une étape, et quand l'issue peut être donnée sans rien perdre. Elle convient mal quand la compréhension tient à une transformation continue qu'il faut suivre sans s'arrêter, ou quand le sujet ne supporte qu'une seule question tenue jusqu'au bout. Love Story a tranché en faisant entrer un conte (matière de vidéo) dans une page (matière de foule), réduit à six états : on choisit le support pour la partie qui en a le plus besoin, et on comprime l'autre. L'effet anniversaire ajoute un cas net : un cours de méthode, où chaque étape est une formule et un graphique à relire, serait une vidéo laborieuse (les formules passent trop vite) et ne demande aucune transformation continue ; c'est une page, et une page sans moteur.

## Quand empiler et quand coller [I]

Le corpus a maintenant un exemplaire de chaque pôle, et le critère se formule à partir de ce que chacun sait faire que l'autre ne sait pas.

- **Empiler** (graphiques dans le flux, aucun élément épinglé) quand chaque étape est une petite différence sur un même dessin (une barre colorée, un agrandissement, un tri, une année de plus), parce que deux états consécutifs restent visibles ensemble et que la comparaison se fait par l'œil sans mémoire ni transition [M, effet anniversaire]. Quand le texte doit pouvoir être long et argumentatif par endroits, parce que le régime unique du paragraphe s'étire sans casser le dispositif. Quand la page doit se lire sans script, s'imprimer, être décrite à une machine ou tenir sur un réseau lent. Quand le budget est celui du dessin et pas celui du code.
- **Coller** (graphique collant, table d'états) quand chaque étape est une réorganisation d'ensemble d'un même objet (1 605 figurines qui changent de rang et de couleur), parce que seule la transformation continue montre que ce sont les mêmes éléments qui se déplacent [M, Love Story]. Quand il faut suspendre un état (griser l'objet) pour poser une question. Quand une fin en exploration libre a du sens. Quand l'objet est unique et que sa constance porte tout le raisonnement.
- **Le coût de chacun** : l'empilé paie chaque marche en une image et se répète quand les marches se ressemblent trop ; le collant paie un moteur, un poids, une agitation permanente et une longueur à motif unique. L'empilé n'a ni état de suspension ni exploration libre ; le collant n'a ni juxtaposition ni lecture sans écran.

La règle provisoire : compter les états. Si l'histoire tient en une douzaine d'images dont chacune diffère de la précédente d'un détail, empiler ; si elle tient en une table de trente états d'un seul objet, coller. Entre les deux, la combinaison existe (des sections empilées autour d'une seule séquence collante courte, ce que le Nielsen Norman Group recommande), mais le corpus n'en a pas encore d'exemplaire.
