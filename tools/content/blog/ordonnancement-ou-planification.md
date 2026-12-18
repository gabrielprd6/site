---
title: Ordonnancement ou planification : quelle différence ?
description: Planification de production et ordonnancement d'atelier ne répondent pas à la même question. Horizon, maille, décisions : la différence, exemples à l'appui.
segment: industrie
hub: /industrie/
related: planifier-atelier-excel, planning-atelier-faux, replanifier-apres-panne
date: 2026-12-18
---
Dans beaucoup d'ateliers, on dit « le planning » pour parler de deux choses très différentes. L'une décide **combien** produire et **quand**, à l'échelle des semaines. L'autre décide **qui fait quoi, sur quelle machine, dans quel ordre**, à l'échelle de la journée. La première, c'est la planification de production. La seconde, c'est l'ordonnancement d'atelier.

Les confondre n'est pas grave en réunion. Ça le devient quand on choisit un outil, ou quand on cherche pourquoi les dates promises ne sont jamais tenues.

## La planification : quoi et combien, sur plusieurs semaines

La planification de production part de la demande : les commandes fermes, les prévisions, les stocks. Elle répond à des questions comme :

- combien de pièces de chaque référence faut-il sortir ce mois-ci ?
- quelles matières commander, et pour quand ?
- l'atelier a-t-il assez de capacité, en heures, pour absorber la charge ?

Elle raisonne en **volumes et en capacités globales**. Une semaine où l'atelier dispose de 600 heures machine et où la charge en demande 650 est une semaine surchargée, et la planification le voit. En revanche, elle ne dit pas dans quel ordre passer les OF sur le tour 2 mardi matin.

C'est souvent ce que fait le module de planification d'un ERP ou d'une GPAO : un calcul des besoins, des dates au plus tôt, une charge par semaine.

## L'ordonnancement : qui, où, dans quel ordre, à quelle heure

L'ordonnancement d'atelier prend le plan comme point de départ et le transforme en séquence d'opérations concrètes. Il répond à d'autres questions :

- sur quelle machine passe l'opération 20 de l'OF 2241 ?
- avant ou après l'OF 2246, sachant que le changement de série coûte un réglage ?
- l'opérateur qui sait régler cette machine est-il présent jeudi ?
- la matière sera-t-elle là au moment où la machine se libère ?

Il raisonne **opération par opération**, avec toutes les contraintes du terrain : les gammes, les temps de réglage, les compétences, les équipes, les arrivées de matière, le passage au contrôle qualité. C'est là que se décide si une commande part à l'heure.

## Les différences, en un tableau

| | Planification de production | Ordonnancement d'atelier |
|---|---|---|
| Question | Quoi et combien ? | Qui, où, dans quel ordre ? |
| Horizon | Semaines, mois | Jour, semaine |
| Maille | Référence, famille, volume | OF, opération, machine |
| Contraintes | Capacité globale, stocks | Gammes, réglages, compétences, matières, qualité |
| Sortie | Un plan de charge, des besoins | Une séquence par machine et par poste |
| Fréquence | Hebdomadaire ou mensuelle | Quotidienne, et après chaque aléa |

## Pourquoi un bon plan ne suffit pas

Un plan de charge peut être parfaitement équilibré sur la semaine et donner un atelier impossible à faire tourner le mardi. Trois raisons reviennent souvent.

**Les réglages.** Le plan compte les heures de production. Il compte rarement le coût de passer d'une série à l'autre. Or l'ordre des OF change le nombre de réglages, donc le temps réellement disponible.

**Les ressources partagées.** Deux machines libres ne servent à rien si une seule personne sait les régler et qu'elle ne peut pas être aux deux endroits. La capacité réelle dépend des compétences présentes, pas seulement des machines.

**Les dépendances.** Une opération ne démarre pas avant la fin de la précédente, ni avant l'arrivée de sa matière, ni avant la levée d'un blocage qualité. Un plan qui raisonne en volumes ignore ces enchaînements.

C'est pour ça qu'on voit des ateliers « à 90 % de charge » où les retards s'accumulent : la charge globale est bonne, l'ordonnancement ne l'est pas.

## Qui fait quoi dans une PME industrielle

Dans une grande usine, la planification et l'ordonnancement sont souvent deux métiers. Dans une PME de 20 à 500 salariés, c'est fréquemment la même personne, ou le chef d'atelier avec le responsable de production. La planification se fait dans l'ERP. L'ordonnancement se fait ailleurs : dans un fichier Excel, au tableau blanc, ou dans la tête de quelqu'un.

Ce n'est pas un défaut d'organisation. C'est que l'ordonnancement est un problème difficile à faire à la main : le nombre d'ordres possibles explose dès qu'on a quelques machines et quelques dizaines d'OF. On s'en sort avec de l'expérience et des règles simples, jusqu'au jour où une panne oblige à tout refaire. Nous détaillons ce point dans [planifier un atelier sur Excel : jusqu'où ça tient](/blog/planifier-atelier-excel/).

## Comment savoir de quoi vous avez besoin

Quelques questions simples pour faire le tri :

- **Vos problèmes sont-ils de volume ou d'ordre ?** Si vous manquez de capacité sur le mois, c'est un sujet de planification. Si la capacité existe mais que les commandes sortent en retard quand même, c'est un sujet d'ordonnancement.
- **Combien de temps vous faut-il pour refaire le planning après une panne ?** Si la réponse se compte en heures, l'ordonnancement est votre point faible. Voir [replanifier après une panne](/blog/replanifier-apres-panne/).
- **Savez-vous expliquer un retard ?** La planification dit qu'on est en retard. L'ordonnancement dit pourquoi : quelle machine, quelle matière, quel contrôle.

## Ce que fait un outil d'ordonnancement

Un logiciel d'ordonnancement prend vos OF, vos gammes, vos machines, vos équipes et vos contraintes, et calcule une séquence réaliste. Les meilleurs permettent aussi de recalculer vite quand la réalité change, et d'expliquer leurs choix au planificateur, qui garde la décision.

C'est l'approche de notre [planificateur-optimisateur pour l'industrie](/industrie/) : il se branche en lecture seule sur l'ERP, qui garde la planification, et prend en charge l'ordonnancement. Un algorithme calcule le planning ; l'IA met les données en forme et explique les choix.
