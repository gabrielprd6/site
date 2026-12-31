---
title: Intégrer son ATS avec Make ou n8n
description: Intégration ATS et automatisation avec Make ou n8n : ce qu'on peut relier, les prérequis (API, webhooks), un exemple de scénario et les limites.
segment: recrutement
related: double-saisie-ats, t4s-automatisation, retrouver-anciens-candidats
summary: Un ATS se relie à vos autres outils par une API, des webhooks ou, à défaut, des fichiers et des emails dédiés. Commencez par les candidatures reçues par email : c'est le flux le plus fréquent et le plus simple à mesurer.
---
Votre ATS centralise les candidatures, et autour de lui tournent d'autres outils : messagerie, agenda, job boards, facturation, outil de visio. Une **intégration ATS par automatisation avec Make ou n8n** relie ces éléments sans développement lourd.

## Ce qu'on peut relier à un ATS

- la **messagerie** : candidatures reçues, accusés de réception ;
- l'**agenda** : planification des entretiens ;
- les **job boards** : diffusion des offres, récupération des candidatures ;
- la **facturation** : facture créée à la validation d'un placement ;
- le **CRM** ou le suivi commercial ;
- les **outils d'IA** : extraction de CV, résumés, recherche ;
- la **messagerie d'équipe** : notifications d'événements importants.

## Les trois portes d'entrée

Selon l'ATS, l'accès aux données passe par :

1. **Une API** : le plus souple. On lit et écrit des candidats, des offres, des statuts.
2. **Des webhooks** : l'ATS prévient en temps réel quand quelque chose change.
3. **Des imports et exports** (fichiers, emails dédiés) : moins élégant, mais souvent suffisant.

Avant tout projet, on vérifie ce que votre ATS propose, et à quelles conditions (certains éditeurs réservent l'API à certaines formules).

## Exemple de scénario

> **Candidature reçue → fiche ATS → accusé de réception.**
> Un email arrive sur l'adresse du poste. Le scénario récupère le CV, une étape d'IA en extrait les champs, le système cherche si le candidat existe déjà, crée ou met à jour la fiche via l'API de l'ATS, puis envoie l'accusé de réception. Le recruteur n'a rien saisi.

## Make ou n8n pour un ATS ?

Les deux conviennent. Prenez **Make** si l'équipe veut suivre et modifier ses scénarios elle-même. Prenez **n8n** quand les flux sont complexes ou que l'on veut maîtriser l'hébergement des données, un point sensible avec des CV. Le détail est dans notre [comparatif](/blog/make-vs-n8n-vs-zapier/).

## Les limites à connaître

- **Sans API**, on peut devoir passer par des fichiers ou des emails.
- **Limites de débit** : l'ATS peut plafonner le nombre de requêtes.
- **Évolutions** : une mise à jour de l'ATS peut casser un scénario, d'où l'intérêt des alertes et d'un suivi.
- **Données personnelles** : voir [IA en recrutement et RGPD](/blog/ia-recrutement-rgpd/).

## Par où commencer

Choisissez un flux simple et fréquent, comme les candidatures par email, et mesurez le temps gagné. Nous vérifions ce que permet votre outil pendant l'[audit gratuit](/audit-gratuit/). Voir aussi la page [cabinets de recrutement](/recrutement/).
