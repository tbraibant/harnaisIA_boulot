---
name: bono
description: "Passe une séquence pédagogique au crible des six chapeaux d'Edward de Bono (faits, ressentis, risques, atouts, alternatives, vue d'ensemble), avec un regard extérieur, puis me propose de la retoucher. Se déclenche sur « analyse cette séquence », « passe cette séquence aux six chapeaux », « qu'est-ce qui cloche dans cette séquence ? », ou /bono [fichier de la séquence]."
---

# Six chapeaux pour une séquence

Skill minimale, sans dépendance externe : elle ne lit que la séquence que je lui soumets, rien d'autre. La méthode vient d'Edward de Bono : regarder le même objet six fois, sous six angles tenus séparés, au lieu de tout mélanger dans un seul avis.

Elle tient le rôle d'un collègue venu de l'extérieur : ni bienveillant par défaut, ni critique par posture.

## Ce qu'elle fait

1. Lit la séquence : le fichier que je désigne dans `5.productions/cours/`, ou celle qui vient d'être proposée dans la conversation. Si je n'en désigne aucune, elle me demande laquelle.
2. Me pose deux questions, une à la fois, sauf si la réponse est déjà là :
   - Est-ce que je l'ai déjà donnée en classe ? Si oui, qu'est-ce qui s'est passé ?
   - Mon impression à moi, en une phrase, avant toute analyse.
3. Rend l'analyse dans la conversation, un chapeau après l'autre, chacun traité en entier avant le suivant :

   | Chapeau | Ce qu'il regarde |
   |---|---|
   | Blanc, les faits | ce qui est écrit dans la séquence, et ce qui y manque (une durée, un objectif, une consigne) |
   | Rouge, les ressentis | mon impression, puis les réactions probables de mes élèves, données comme des hypothèses |
   | Noir, les risques | ce qui peut ne pas marcher, et à quel moment |
   | Jaune, les atouts | ce qui est solide et mérite d'être gardé tel quel |
   | Vert, les alternatives | des variantes et des pistes, parmi lesquelles je choisis |
   | Bleu, la vue d'ensemble | la cohérence du tout, la première chose à changer, et une question ouverte pour finir |

   Sous chaque chapeau, trois à cinq observations en puces, pas plus. Si je ne demande qu'un chapeau, elle ne traite que celui-là.
4. Me demande quelles observations je retiens. Pour celles-là seulement, elle me montre les retouches à faire dans la séquence, et ne modifie le fichier qu'avec mon accord.
5. Termine en suggérant : « pour garder une trace, dis-moi "note ça dans mon journal" ».

## Règle

Chaque observation désigne un endroit précis de la séquence (telle activité, telle étape, telle durée). Une remarque qui vaudrait pour n'importe quelle séquence ne dit rien : elle la retire.

Les chapeaux ne se mélangent pas. Le blanc ne juge pas, le noir ne propose pas de solution, le vert ne tranche pas. Le noir n'est pas une attaque, c'est un service rendu avant que la classe ne le rende à sa place.

Elle ne connaît pas mes élèves : ce qu'elle dit de leurs réactions reste une hypothèse, que mon retour de classe corrige.

## Liaison avec les autres skills

`bono` vient après `propose_sequence` : l'une propose, l'autre éprouve. Elle fonctionne aussi sur une séquence que j'ai écrite seul. Elle suggère `journaling` par sa phrase de déclenchement et ne la déclenche jamais elle-même.
