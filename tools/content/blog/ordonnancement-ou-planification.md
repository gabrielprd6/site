---
title: Ordonnancement : définition, exemple et méthodes
h1: Ordonnancement : définition, exemple et différence avec la planification
description: L'ordonnancement fixe l'ordre des opérations sur chaque machine. Définition, exemple avec trois commandes, règles courantes et différence avec la planification.
segment: industrie
hub: /industrie/
related: planifier-atelier-excel, planning-atelier-faux, replanifier-apres-panne
date: 2026-12-18
summary: L'ordonnancement décide dans quel ordre, sur quelle machine et à quelle heure passe chaque ordre de fabrication (OF). La planification, elle, fixe les quantités à produire sur les prochaines semaines.
---
## Définition de l'ordonnancement

**L'ordonnancement de la production consiste à fixer l'ordre de passage des opérations sur chaque machine et chaque poste, avec une heure de début et de fin.** Il tient compte des délais promis, des réglages, des personnes présentes et de l'arrivée des matières.

Le mot sert aussi en informatique, pour l'ordre d'exécution des tâches, et en gestion de projet. Cet article parle d'atelier.

## Un exemple avec trois commandes

Un tour démarre à 8 h, déjà réglé pour l'inox. Passer d'une matière à l'autre demande une heure de réglage. Trois OF attendent (chiffres illustratifs) :

| OF | Matière | Durée | À finir avant |
|---|---|---|---|
| A | Inox | 3 h | 12 h |
| B | Acier | 2 h | 17 h |
| C | Inox | 2 h | 14 h |

**Dans l'ordre d'arrivée (A, B, C)**, il faut deux réglages :

- A de 8 h à 11 h ;
- réglage, puis B de 12 h à 14 h ;
- réglage, puis C de 15 h à 17 h. C sort avec **3 heures de retard**.

**Dans l'ordre A, C, B**, un seul réglage suffit :

- A de 8 h à 11 h ;
- C de 11 h à 13 h ;
- réglage, puis B de 14 h à 16 h. **Les trois OF sont à l'heure**, et le tour se libère une heure plus tôt.

La charge de travail est la même dans les deux cas. Seul l'ordre a changé. Avec trois OF, on trouve la bonne séquence de tête. Avec dix OF, il existe déjà plus de trois millions d'ordres possibles.

## Les règles d'ordonnancement les plus courantes

À la main, on s'appuie sur une règle de priorité :

| Règle | Principe | Son défaut |
|---|---|---|
| Premier arrivé, premier servi | On suit l'ordre des commandes | Ignore les délais et les réglages |
| Date de livraison la plus proche | L'OF le plus pressé passe d'abord | Peut multiplier les réglages |
| Opération la plus courte | On vide vite la file d'attente | Les longues opérations attendent |
| Regroupement par réglage | On enchaîne les séries semblables | Une urgence peut patienter |

On distingue aussi deux façons de caler les dates. **Au plus tôt**, chaque opération démarre dès que possible, ce qui laisse de la marge mais crée des encours. **Au plus tard**, on part de la date de livraison et on remonte : les encours baissent, et le moindre aléa met en retard.

Dans un vrai atelier, vous mélangez ces règles selon le jour et la machine.

## Ordonnancement ou planification : quelle différence ?

Dans votre atelier, « le planning » désigne sans doute deux choses. L'une décide **combien** produire et **quand**, à l'échelle des semaines. L'autre décide **qui fait quoi, sur quelle machine, dans quel ordre**, à l'échelle de la journée. La première, c'est la planification de production. La seconde, c'est l'ordonnancement d'atelier.

La confusion coûte cher quand vous choisissez un outil ou cherchez pourquoi les dates promises glissent.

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

Il raisonne **opération par opération**, avec toutes les contraintes du terrain : les gammes, les temps de réglage, les compétences, les équipes, les arrivées de matière, le passage au contrôle qualité. Le départ à l'heure d'une commande se joue à ce niveau.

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

**Les réglages.** Le plan compte les heures de production. Il compte rarement le coût de passer d'une série à l'autre. Or l'ordre des OF change le nombre de réglages, donc le temps disponible.

**Les ressources partagées.** Deux machines libres ne servent à rien si une seule personne sait les régler et qu'elle ne peut pas être aux deux endroits. La capacité réelle dépend des compétences présentes, pas seulement des machines.

**Les dépendances.** Une opération ne démarre pas avant la fin de la précédente, ni avant l'arrivée de sa matière, ni avant la levée d'un blocage qualité. Un plan qui raisonne en volumes ignore ces enchaînements.

C'est pour ça qu'on voit des ateliers « à 90 % de charge » où les retards s'accumulent : la charge globale est bonne, l'ordonnancement ne l'est pas.

## Qui fait quoi dans une PME industrielle

Dans une grande usine, la planification et l'ordonnancement sont souvent deux métiers. Dans une PME de 20 à 500 salariés, c'est fréquemment la même personne, ou le chef d'atelier avec le responsable de production. La planification se fait dans l'ERP. L'ordonnancement se fait ailleurs : dans un fichier Excel, au tableau blanc, ou dans la tête de quelqu'un.

Votre organisation n'y est pour rien. L'ordonnancement est difficile à faire à la main : le nombre d'ordres possibles explose dès qu'on a quelques machines et quelques dizaines d'OF. On s'en sort avec de l'expérience et des règles simples, jusqu'au jour où une panne oblige à tout refaire. Nous détaillons ce point dans [planifier un atelier sur Excel : jusqu'où ça tient](/blog/planifier-atelier-excel/).

## Comment savoir de quoi vous avez besoin

Quelques questions simples pour faire le tri :

- **Vos problèmes sont-ils de volume ou d'ordre ?** Si vous manquez de capacité sur le mois, c'est un sujet de planification. Si la capacité existe mais que les commandes sortent en retard quand même, c'est un sujet d'ordonnancement.
- **Combien de temps vous faut-il pour refaire le planning après une panne ?** Si la réponse se compte en heures, l'ordonnancement est votre point faible. Voir [replanifier après une panne](/blog/replanifier-apres-panne/).
- **Savez-vous expliquer un retard ?** La planification dit qu'on est en retard. L'ordonnancement dit pourquoi : quelle machine, quelle matière, quel contrôle.

## Ce que fait un outil d'ordonnancement

Un logiciel d'ordonnancement prend vos OF, vos gammes, vos machines, vos équipes et vos contraintes, et calcule une séquence réaliste. Les meilleurs permettent aussi de recalculer vite quand la réalité change, et d'expliquer leurs choix au planificateur, qui garde la décision.

C'est l'approche de notre [planificateur-optimisateur pour l'industrie](/industrie/) : il se branche en lecture seule sur l'ERP, qui garde la planification, et prend en charge l'ordonnancement. Un algorithme calcule le planning ; l'IA met les données en forme et explique les choix.
