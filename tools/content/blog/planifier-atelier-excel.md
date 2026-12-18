---
title: Planifier un atelier sur Excel : jusqu'où ça tient
description: Excel reste l'outil de planification de nombreux ateliers. Ce qu'il fait bien, les signes qu'il ne suffit plus, et comment en sortir sans tout jeter.
segment: industrie
hub: /industrie/
related: ordonnancement-ou-planification, replanifier-apres-panne, planning-atelier-faux
date: 2026-12-18
---
Dans une grande partie des PME industrielles, le planning d'atelier vit dans un fichier Excel. Un onglet par semaine, une ligne par machine, des cellules colorées pour les OF, quelques formules pour la charge. Il a été construit par quelqu'un qui connaît l'atelier par cœur, et il fonctionne.

Jusqu'au jour où il ne fonctionne plus. Pas d'un coup : petit à petit, à mesure que l'atelier grossit, que les références se multiplient et que les clients raccourcissent les délais. Voici comment repérer ce moment, et quoi faire.

## Ce qu'Excel fait très bien

Il faut commencer par là, parce que le tableur a de vraies qualités pour planifier un atelier :

- **Tout le monde sait s'en servir.** Pas de formation, pas de licence à négocier.
- **Il s'adapte à tout.** Une nouvelle machine, une règle maison, une couleur pour les urgences : on l'ajoute en deux minutes.
- **Il donne une vue d'ensemble.** Une semaine d'atelier tient sur un écran.
- **Il est à vous.** Aucun éditeur ne décide de ce qu'il affiche.

Pour un atelier de quelques machines, avec des séries longues et peu d'aléas, ça suffit largement. Le problème n'est pas Excel. Le problème est ce qu'on lui demande quand l'atelier se complique.

## Ce qu'Excel ne fait pas

Un tableur stocke et affiche. Il ne **calcule pas un ordonnancement**. Toute la logique (quel OF avant quel autre, sur quelle machine, en tenant compte de quoi) reste dans la tête de la personne qui remplit les cellules.

Concrètement, Excel ne sait pas :

- vérifier qu'une opération ne démarre pas avant la fin de la précédente dans la gamme ;
- tenir compte de la matière qui n'arrivera que jeudi ;
- savoir que seuls deux opérateurs savent régler le centre d'usinage, et qu'un des deux est en congé ;
- regrouper les OF pour limiter les réglages ;
- recalculer la suite quand une machine tombe en panne.

Tout ça, le planificateur le fait de tête. Et il le fait bien, tant que le nombre de combinaisons reste raisonnable.

## Les signes que le fichier ne suffit plus

Personne ne décide un matin que « le fichier ne marche plus ». On s'en rend compte à des signaux qui s'accumulent. Si vous en reconnaissez plusieurs, le tableur a atteint sa limite.

**Refaire le planning prend des heures.** Après une panne ou une commande urgente, il faut déplacer des dizaines de cellules à la main, vérifier les enchaînements, prévenir l'atelier. Pendant ce temps, la production tourne sur l'ancienne version.

**Une seule personne sait le tenir.** Le jour où elle est absente, le planning se fige. Personne n'ose toucher aux formules ni aux couleurs.

**Les versions se multiplient.** Le fichier circule par mail. Le chef d'équipe imprime celle de lundi, le commercial regarde celle de mardi, la direction en a une troisième.

**Les dates de livraison sont estimées au jugé.** Quand un client demande « pour quand ? », on reconstruit mentalement le planning pour répondre. La réponse dépend de qui décroche.

**Les retards s'expliquent après coup.** On constate qu'une commande est en retard, on reconstitue l'histoire en interrogeant trois personnes.

**Le fichier devient fragile.** Des macros que personne ne comprend, des liens vers d'autres fichiers, des onglets cachés. Une mauvaise manipulation et tout est à refaire.

## Pourquoi ça casse à partir d'une certaine taille

L'ordonnancement est un problème combinatoire. Avec cinq OF sur une machine, il y a 120 ordres possibles. Avec dix, plus de trois millions. Ajoutez plusieurs machines, des gammes à plusieurs opérations, des temps de réglage qui dépendent de l'ordre et des compétences limitées : aucun humain ne peut comparer toutes les options.

Le planificateur s'en sort avec des règles simples (« les urgences d'abord », « on regroupe l'inox ») et beaucoup d'expérience. Ça donne un planning acceptable, rarement le meilleur, et surtout long à reconstruire quand quelque chose change. Nous expliquons pourquoi ce changement arrive vite dans [pourquoi un planning d'atelier devient faux en 48 h](/blog/planning-atelier-faux/).

## Sortir d'Excel sans tout jeter

Sortir d'Excel ne veut pas dire perdre ce qui marche. Une transition raisonnable garde le meilleur du fichier :

1. **Garder Excel comme source.** Vos fichiers contiennent un savoir précieux : temps de réglage, règles d'enchaînement, exceptions. Ils peuvent alimenter un outil de calcul au lieu d'être recopiés.
2. **Écrire les règles qui sont dans les têtes.** « Pas d'acier le vendredi sur cette machine », « ce poste ne tourne pas la nuit ». Les formuler en phrases simples, et les faire valider par la personne qui les connaît.
3. **Faire tourner les deux en parallèle.** L'ancien planning continue pendant que le nouvel outil calcule le sien. On compare sur des situations vécues : une panne, une urgence, un retard matière.
4. **Basculer quand le planificateur est convaincu.** Pas avant.

## Ce qu'apporte un outil d'ordonnancement

Un logiciel d'ordonnancement fait le calcul qu'Excel ne fait pas : il respecte les enchaînements, les capacités, les compétences et les matières, et il recalcule quand la réalité change. Le planificateur garde la main sur les décisions et passe son temps à arbitrer plutôt qu'à déplacer des cellules.

C'est ce que fait notre [planificateur-optimisateur pour l'industrie](/industrie/) : un agent IA lit vos fichiers Excel et vos exports ERP, un algorithme calcule le planning, et vous ajustez avant de publier. Vos fichiers peuvent rester une source de données.
