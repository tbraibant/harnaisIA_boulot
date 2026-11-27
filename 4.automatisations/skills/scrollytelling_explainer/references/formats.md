# Les trois formats

Le chantier produit trois documents qui se suivent : le séquencier (porte 6), le script (porte 7), le montage (porte 8). Aucun n'est un tableau. Un tableau Markdown se lit bien par un modèle et mal par un humain dès qu'une cellule dépasse trois mots, et c'est l'humain qui relit.

## Le séquencier

Le documentaire de télévision a réglé la question avec un séquencier en séquences numérotées, chacune résumée en un paragraphe, entre le synopsis et le scénario. On reprend cette forme.

Le séquencier vit dans `sequencier.md`, à côté du document de travail, avec un titre, une date et une version, en métadonnées facultatives ou en texte ; le document de travail n'en garde que les décisions. Chaque séquence est un bloc court, titré et numéroté, qui répond toujours aux six mêmes questions dans le même ordre, en phrases.

## L'ossature, avant la prose

Le séquencier s'écrit en deux temps. D'abord l'ossature, qui tient en une page : une ligne par séquence, groupée par fil, qui dit le concept posé et ce qu'il ouvre. Elle s'écrit en tête du fichier, l'auteur la valide, puis elle reste comme sommaire.

> **Fil 2. Pourquoi le modèle fait-il ça ?**
> 7. L'entraînement par récompense → permet de comprendre pourquoi la réussite l'emporte sur le doute.
> 8. L'alignement → permet de comprendre pourquoi un modèle utile peut être dangereux sans intention.

La première ligne dit d'où part le lecteur : l'idée reçue, l'actualité ou l'image qui lui vient d'abord, pas ce que la logique de l'exposé voudrait poser en premier. La dernière dit ce qu'il emporte, la liste des concepts qui lui serviront ailleurs. Entre les deux, chaque concept convoqué a été posé avant d'être utilisé ; si une ligne s'appuie sur un concept qui n'apparaît nulle part au-dessus, l'ordre est faux et c'est ici qu'on le corrige, pas après vingt séquences rédigées.

## Gabarit d'une séquence

> **Séquence 4. Le cerveau sous stress.**
> *Le concept posé ici et ce qu'il ouvre* : le stress chronique n'est pas une émotion mais un état physiologique mesurable ; sans cela, la suite sur l'hippocampe reste une impression.
> *Ce qu'on voit* : le schéma du cerveau s'allume zone par zone à mesure qu'on descend.
> *Ce qu'on dit* : deux ou trois phrases de commentaire, ou l'idée du commentaire.
> *D'où ça vient* : étude X (source 12 du dossier), chiffre Y (source 3).
> *Manque* : rien, ou « il faudrait une image de… », ou « on n'a pas de chiffre pour… ».
> *Passage à la suite* : le schéma se fond dans la courbe de la séquence 5.

Les intitulés *Le concept posé ici et ce qu'il ouvre* et *Ce qu'on dit* sont cités par le rôle `relecteur_enfant` (`4.automatisations/sous_agents/relecteur_enfant.md`) : les renommer ici oblige à les renommer là-bas.

## Règles

- La ligne *D'où ça vient* désigne une source du dossier, jamais une source de mémoire. Une affirmation sans source du dossier va dans *Manque*.
- La ligne *Manque* alimente `liste_de_recherches.md`, rangée par usage : pour comprendre (une question sans réponse dans le corpus), pour prouver (un chiffre ou une étude à trouver), pour illustrer (une image, un cas, une scène). Ce n'est pas du fact-checking, c'est de la recherche d'information ; la skill la liste, l'auteur la fait ou la délègue.
- La ligne *Passage à la suite* est la transition visuelle ou logique. Une séquence sans passage est un indice de fil cassé.
- Une version 2 du séquencier remplace la version 1 dans la section, avec une ligne d'en-tête qui dit pourquoi (« version 2, après recherche sur… », « version 2, après le rapport du relecteur_enfant »).
- Le titre de la séquence est une phrase ou un syntagme qui dit le contenu, pas un numéro seul.
- La ligne *Passage à la suite* porte l'escalier : ce que le lecteur sait maintenant, et la question qui vient. Une séquence dont on ne peut pas écrire ces deux phrases n'a pas sa place.
- Les citations sont traduites en français ; l'original est conservé au script en note de source.
- Un chiffre n'entre que si la séquence peut dire en une phrase ce qui a été mesuré et sur quoi. Un chiffre dont le protocole ne tient pas en une phrase sort, quelle que soit sa force (observé le 17 septembre 2026).
- Une phrase qui resterait vraie quoi qu'il arrive n'apprend rien et sort aussi (« aucune loi n'est votée » une semaine après l'événement).
- Pour le reste, la doctrine de compréhension du `SKILL.md` s'applique et ne se répète pas ici.

## Relecture du séquencier

Deux relectures, par deux rôles déclarés qui reçoivent chacun le séquencier intégral et rien d'autre : `relecteur_enfant`, qui vérifie d'abord que chaque phrase se comprend, puis demande « pourquoi ? » jusqu'à ce que le texte ne réponde plus, et `relecteur_eco`, qui ne vérifie sur un plan que l'architectonique. Sans délégation possible, le même agent mène les deux passes séparément et le dit. Un trou de « pourquoi » se répare ici en ajoutant une séquence, pas plus tard en réécrivant une phrase.

## Le script

Le texte lu, et rien d'autre : un intertitre par séquence, puis le texte en paragraphes, les sources en fin de séquence. Il se lit d'un trait, comme un article. Aucune indication d'image, aucune indication d'animation, aucune colonne. C'est ce document que reçoivent les relecteurs, c'est lui qu'on resserre, c'est lui que l'auteur valide.

Raison : le texte porte toute la compréhension. Une colonne d'intentions visuelles à côté de lui fait qu'on ne le lit plus d'un trait, et le défaut d'enchaînement passe inaperçu. Observé le 18 septembre 2026 : envoyer au relecteur un script à deux colonnes a demandé trois phrases d'explication sur la façon de le lire.

## Le montage

Le même texte, figé, avec ce que le lecteur voit en face. C'est le seul document que voient les développeurs. Un bloc par pas de défilement, jamais un tableau.

> **Séquence 6, pas 1. Exemple fictif à remplacer par les faits du corpus.**
>
> Une bibliothèque reçoit vingt livres. Douze sont des romans et huit des essais.
>
> *À l'écran* : vingt rectangles apparaissent, puis se répartissent en deux groupes nommés. Le lecteur suit les mêmes livres pendant leur déplacement.
> *Effet* : le défilement déclenche la répartition, qui se termine puis garde son dernier état.
> *Ressources* : scène SVG, sans image externe.
> *Sources* : jeu de données fictif de cet exemple ; à remplacer avant publication.

**La carte de relief, en tête du montage.** Avant les blocs, une ligne par séquence, toujours dans le même ordre : le régime, ce que fait le lecteur, l'objet qui tient l'écran. L'auteur la valide, puis elle reste comme sommaire, et un programme peut y compter les suites de lignes au même régime.

> 5. Le tri des livres. *Régime* : colonne. *Le lecteur* : lit. *À l'écran* : les vingt rectangles, de la séquence 5 à la séquence 8.
> 6. À vous de trier. *Régime* : colonne. *Le lecteur* : agit. *À l'écran* : les vingt rectangles.
> 9. D'une bibliothèque à l'autre. *Régime* : image large. *Le lecteur* : lit. *À l'écran* : deux bâtiments côte à côte, cette séquence seulement.

Les régimes se nomment avec les mots de la charte du chantier, et restent les mêmes d'un bout à l'autre de la carte.

La ligne *À l'écran* décrit l'image avec assez de mots pour qu'on la voie en lisant. Test du montage : relu en entier, il doit faire comprendre la même chose que le script seul. S'il en fait comprendre moins, une coupe est allée trop loin et le texte revient.
