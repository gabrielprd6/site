---
title: IA et planning d'atelier : son rôle, ses limites
h1: IA et planning d'atelier : ce que l'IA fait, ce qu'elle ne doit pas faire
description: L'IA peut aider à planifier un atelier, mais pas n'importe comment. Ce qu'elle fait bien, ce qu'elle ne doit pas faire, et les garde-fous à exiger d'un outil.
segment: industrie
hub: /industrie/
related: ordonnancement-ou-planification, planning-atelier-faux, replanifier-apres-panne
date: 2026-12-18
summary: L'IA sait lire vos données et expliquer un planning. Confiez le calcul à un algorithme d'optimisation et la décision au planificateur.
---
On vous propose peut-être un « planning d'atelier généré par l'IA ». Les modèles de langage, ceux des assistants conversationnels, lisent et rédigent très bien mais calculent mal sous contraintes. Un planning demande les deux.

La grille ci-dessous montre où l'IA a sa place dans la planification de production, et où elle n'en a pas.

## Ce que l'IA fait bien

### Mettre les données en forme

Un modèle de langage excelle à cette tâche. Dans un atelier, les données utiles à la planification sont dispersées et hétérogènes : exports de l'ERP, fichiers Excel construits au fil des années, notes libres, mails de fournisseurs. Une IA sait lire ces sources et les transformer en informations structurées : des machines, des opérateurs, des commandes, des matières, des gammes.

Elle sait aussi repérer ce qui manque ou ce qui semble incohérent : une gamme sans temps de réglage, une machine qui apparaît sous deux noms, une commande sans date.

### Comprendre une phrase d'atelier

« Tour 2 en panne depuis 10 h, fin jeudi 14 h. » Un chef d'équipe n'a pas le temps de remplir un formulaire. L'IA comprend la phrase et la transforme en événement précis : quelle machine, quel début, quelle fin estimée.

Même chose pour les règles : « pas d'acier le vendredi sur cette machine », « ce poste n'est pas disponible la nuit ». L'IA aide à les formuler proprement, puis un responsable les valide.

### Expliquer

Un planning calculé est difficile à lire : pourquoi cet OF passe-t-il avant celui-là ? Pourquoi cette commande est-elle en retard ? L'IA sait traduire le résultat d'un calcul en explication claire : « l'OF 2250 est en retard parce que le tour 2 est arrêté jusqu'à jeudi et que le centre d'usinage est saturé ».

Elle peut aussi poser les bonnes questions : « vous n'avez indiqué aucun temps de réglage pour cette machine, est-ce normal ? »

## Ce que l'IA ne doit pas faire

### Calculer le planning elle-même

Un modèle de langage produit du texte plausible. Il ne vérifie pas que chaque opération respecte sa gamme, que chaque machine n'est occupée qu'une fois à la fois, que la matière est là avant le démarrage. Il peut produire un planning qui a l'air juste et qui contient une machine en double, une opération avant celle dont elle dépend, ou un opérateur à deux endroits.

L'ordonnancement d'atelier est un problème de calcul sous contraintes. Il existe des **algorithmes d'optimisation** conçus pour ça : ils explorent les combinaisons possibles et respectent les contraintes par construction. Exigez que le planning vienne d'un tel algorithme. Pour comprendre la nature du problème, voir [ordonnancement ou planification : quelle différence ?](/blog/ordonnancement-ou-planification/).

### Décider à la place du planificateur

Même calculé correctement, un planning reste une proposition. Le planificateur connaît des choses que les données ignorent : le client qu'il ne faut surtout pas décevoir cette semaine, l'opérateur qui revient de congé et qu'on ne met pas sur la machine la plus délicate. Rien ne doit partir à l'atelier sans sa validation.

### Agir sans aperçu

Une IA qui modifie le planning publié directement, sans montrer ce qui change, est dangereuse. Chaque modification doit passer par un aperçu et une confirmation. Une seule version publiée, un brouillon séparé, et un journal de qui a changé quoi.

### Remplir les trous en silence

Face à une donnée manquante, une IA a tendance à combler : un temps de réglage absent devient une valeur « raisonnable », une date manquante devient une date probable. Refusez ce comportement. Une donnée absente doit être signalée comme absente. Un zéro silencieux rend un planning faux sans que personne le sache (voir [pourquoi un planning d'atelier devient faux en 48 h](/blog/planning-atelier-faux/)).

## La bonne répartition des rôles

Un outil sérieux sépare les rôles :

| Étape | Qui s'en charge |
|---|---|
| Lire et structurer les données | Un agent IA |
| Calculer le planning | Un algorithme d'optimisation |
| Expliquer les choix et les retards | L'IA |
| Ajuster, valider, publier | Le planificateur |

Puis la boucle recommence : l'IA explique, le planificateur ajuste, l'algorithme recalcule.

## Les garde-fous à exiger

Si vous évaluez un outil de planning d'atelier qui utilise l'IA, voici les questions à poser :

- **Qui calcule le planning ?** La réponse attendue : un algorithme. Le modèle de langage ne calcule pas.
- **L'outil écrit-il dans votre ERP ?** Le plus sûr est un accès en lecture seule, avec un retour par fichier quand vous le décidez.
- **Que reçoit l'IA ?** Seulement ce dont elle a besoin, avec les noms des clients et des opérateurs remplacés par des codes.
- **Vos données servent-elles à entraîner un modèle pour d'autres ?** La réponse doit être non.
- **Que se passe-t-il si l'IA ne répond pas ?** Le planning publié doit rester consultable et exportable, et chaque action doit exister aussi en bouton.
- **Les données manquantes sont-elles visibles ?** Un rapport de qualité des données, dès le premier jour, est un bon signe.

## Notre approche

C'est la répartition que nous avons retenue pour notre [planificateur-optimisateur pour l'industrie](/industrie/) : un agent IA met vos données en forme, un algorithme calcule le planning, l'IA explique, et vous ajustez avant de publier. L'ERP reste en lecture seule, rien n'est publié sans validation, et l'outil fonctionne aussi sans l'assistant.
