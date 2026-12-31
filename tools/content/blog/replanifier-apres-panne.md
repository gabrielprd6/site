---
title: Replanifier après une panne : ce qu'il faut recalculer
description: Une machine s'arrête : quelles opérations déplacer, que figer, qui prévenir. La méthode pour replanifier un atelier après une panne, sans tout reconstruire.
segment: industrie
hub: /industrie/
related: planning-atelier-faux, planifier-atelier-excel, ordonnancement-ou-planification
date: 2026-12-18
summary: Notez l'heure réelle de l'arrêt et une fin estimée, figez ce qui est lancé, listez les OF touchés en cascade, comparez les options, puis publiez une seule version du planning.
---
Il est 10 h 05 et le tour 2 s'arrête. Le technicien de maintenance parle d'une pièce à commander, retour prévu jeudi après-midi. Dans l'atelier, tout le monde sait que le planning de la semaine vient de devenir faux. Vous devez décider quoi recalculer, et dans quel ordre.

Replanifier après une panne est l'exercice le plus fréquent et le plus stressant pour un planificateur. La méthode qui suit fonctionne avec ou sans outil.

## 1. Qualifier la panne avant de toucher au planning

Avant de déplacer quoi que ce soit, il faut trois informations :

- **quelle ressource** est touchée : une machine, un poste, une équipe entière ;
- **depuis quand** : l'heure réelle de l'arrêt, pas l'heure à laquelle on l'apprend ;
- **jusqu'à quand**, même approximativement : « fin jeudi 14 h » vaut mieux que « on ne sait pas ».

Si la durée est inconnue, on fait une hypothèse et on la note comme telle. Un planning construit sur « retour jeudi, à confirmer » est utile. Un planning qui ignore la panne en attendant d'en savoir plus ne l'est pas.

## 2. Figer ce qui est déjà engagé

On oublie souvent cette étape, et le désordre vient de là. Tout ce qui est **en cours ou déjà lancé** doit rester en place :

- l'opération en cours sur les autres machines ;
- les OF dont la matière est déjà débitée ou préparée ;
- les réglages déjà faits ;
- les livraisons dont le transport est réservé.

Replanifier ne veut pas dire repartir d'une feuille blanche. Si on déplace aussi ce qui tourne déjà, on crée des réglages inutiles, des pièces à moitié faites et des opérateurs qui ne savent plus quoi faire.

## 3. Lister les opérations touchées, directement et par ricochet

La panne touche d'abord les opérations prévues sur la machine arrêtée. Mais l'effet se propage :

- **les opérations suivantes dans la gamme** : si l'usinage de l'OF 2244 est bloqué, son contrôle qualité et sa livraison le sont aussi ;
- **les machines de repli** : si une autre machine peut faire le travail, sa propre file va s'allonger et décaler d'autres OF ;
- **les ressources partagées** : un régleur mobilisé pour basculer une série sur une machine de repli n'est plus disponible ailleurs.

Le calcul à la main devient alors difficile. Une panne de deux jours sur une machine peut toucher une dizaine d'OF en cascade. Il faut voir l'impact complet **avant** de décider, sinon on découvre les conséquences au fil de la semaine.

## 4. Chercher les options, puis les comparer

Il y a rarement une seule bonne réponse. Les options habituelles :

- **reporter** les opérations après la réparation, si les délais le permettent ;
- **basculer** sur une machine de repli, en acceptant un réglage et parfois un temps de cycle plus long ;
- **réordonner** pour avancer des OF qui n'ont pas besoin de la machine arrêtée ;
- **sous-traiter** une opération, si c'est possible et rentable ;
- **renégocier une date** avec un client, quand rien d'autre ne marche.

L'important est de comparer les options sur les mêmes critères : combien d'OF passent en retard, de combien, lesquels sont prioritaires, combien de réglages supplémentaires. Un bon outil d'ordonnancement fait ce calcul sur une copie du planning et affiche l'avant et l'après côte à côte.

## 5. Décider, puis publier une seule version

Une fois l'option choisie, le nouveau planning doit remplacer l'ancien **partout en même temps**. Avec deux versions en circulation, quelqu'un finit toujours par travailler sur la mauvaise.

En pratique :

- une seule version publiée, datée ;
- les postes concernés reçoivent leur nouvelle liste du jour ;
- les chefs d'équipe savent ce qui a changé et pourquoi ;
- le commercial sait quelles dates client bougent.

## 6. Expliquer les retards qui restent

Pour les retards inévitables, dites **pourquoi** : « l'OF 2250 part vendredi au lieu de mercredi parce que le tour 2 est arrêté jusqu'à jeudi et que la machine de repli est saturée ». Une explication claire évite les tensions avec le client et aide à décider s'il faut accélérer la réparation.

## Ce qui rend la replanification lente

Dans la plupart des ateliers, replanifier après une panne prend du temps pour trois raisons :

1. **l'information arrive tard ou mal** : la panne est signalée oralement, sans heure de fin ;
2. **l'impact se calcule à la main** : on déplace des cellules dans un fichier en vérifiant les enchaînements de tête (voir [planifier un atelier sur Excel](/blog/planifier-atelier-excel/)) ;
3. **la diffusion est manuelle** : on réimprime, on rappelle, on envoie des mails.

Chacune de ces étapes peut être raccourcie. La première avec une déclaration simple, en une phrase. La deuxième avec un outil de calcul. La troisième avec une liste du jour à chaque poste, mise à jour à la publication.

## Comment s'y prend notre planificateur

Dans notre [planificateur-optimisateur pour l'industrie](/industrie/), le chef d'équipe déclare la panne en une phrase, comme il la dirait. L'impact s'affiche avant toute modification. Le planificateur confirme, le planning est recalculé par un algorithme, et ce qui est déjà en cours ou lancé reste figé. L'avant et l'après sont comparés, chaque retard affiche sa cause, et la nouvelle version part vers les postes concernés.
