---
title: Automatiser Excel : 5 méthodes, de la formule au scénario
h1: Automatiser Excel : cinq méthodes et laquelle choisir
description: Automatiser un tableau Excel avec Power Query, une macro, Office Scripts, Make ou n8n : ce que fait chaque méthode, ses limites et comment choisir.
segment: pme
hub: /automatisation-make-n8n/
related: automatiser-reporting, outils-automatisation-pme, planifier-atelier-excel
date: 2026-12-31
summary: Pour nettoyer et rassembler des données, prenez Power Query. Pour rejouer une suite de clics, une macro ou un script Office. Pour qu'un tableau se remplisse depuis un email, un formulaire ou un CRM, passez par Power Automate, Make ou n8n.
sources: Microsoft, automatiser des tâches avec l'enregistreur de macro | https://support.microsoft.com/fr-fr/excel/automate-tasks-with-the-macro-recorder ;; Microsoft, présentation des scripts Office dans Excel | https://support.microsoft.com/fr-fr/excel/office-scripts/introduction-to-office-scripts-in-excel ;; Microsoft, exécuter des scripts Office avec Power Automate | https://learn.microsoft.com/fr-fr/office/dev/scripts/develop/power-automate-integration ;; Microsoft, qu'est-ce que Power Query | https://learn.microsoft.com/fr-fr/power-query/power-query-what-is-power-query
sources_date: 2026-12-31
---
Chaque lundi, vous ouvrez un export, supprimez trois colonnes, refaites la mise en forme et copiez le résultat dans un autre fichier. **Automatiser Excel** consiste à confier cette suite de gestes au logiciel. Il existe cinq façons de le faire, et la bonne dépend d'une question : d'où viennent vos données ?

## Les cinq méthodes en un tableau

| Méthode | Pour quoi faire | Faut-il coder ? |
|---|---|---|
| Tableaux et formules | Des calculs qui suivent quand vous ajoutez des lignes | Non |
| Power Query | Importer, nettoyer et rassembler des fichiers | Non |
| Macro | Rejouer une suite d'actions dans Excel | Non pour enregistrer, oui pour adapter |
| Office Scripts | La même idée, dans Excel en ligne et Microsoft 365 | Non pour enregistrer, oui pour adapter |
| Power Automate, Make ou n8n | Relier Excel à vos autres outils | Rarement |

## 1. Les tableaux et les formules

Commencez par là. Sélectionnez vos données et faites **Ctrl + T** : Excel les transforme en tableau. Les formules se recopient sur chaque nouvelle ligne, et vos graphiques suivent.

Ajoutez un tableau croisé dynamique pour les totaux par mois ou par client. Beaucoup de fichiers qu'on veut « automatiser » ont seulement besoin de ces deux réglages.

## 2. Power Query, pour les exports à nettoyer

[Power Query](https://learn.microsoft.com/fr-fr/power-query/power-query-what-is-power-query) se trouve dans l'onglet Données. Il se connecte à une source, comme un fichier CSV ou un dossier entier, et enregistre chaque étape de nettoyage : colonnes supprimées, dates corrigées, fichiers empilés.

La semaine suivante, vous remplacez le fichier et vous cliquez sur **Actualiser tout**. Toutes les étapes se rejouent.

C'est la méthode à essayer si vous recevez toujours le même export.

## 3. La macro, pour rejouer vos clics

L'[enregistreur de macro](https://support.microsoft.com/fr-fr/excel/automate-tasks-with-the-macro-recorder) note vos actions et les rejoue à la demande, avec un raccourci clavier ou un bouton. Il se trouve dans l'onglet Développeur.

Deux pièges à connaître :

- il enregistre aussi vos erreurs. Répétez la manipulation une fois avant de lancer l'enregistrement ;
- une macro enregistrée sur les lignes 1 à 50 ignore la ligne 51. Il faut alors modifier le code, écrit en VBA.

Notez aussi qui l'a créée et ce qu'elle fait. Une macro dont l'auteur a quitté l'entreprise devient vite un fichier que personne n'ose toucher.

## 4. Office Scripts, pour Excel en ligne

Les [scripts Office](https://support.microsoft.com/fr-fr/excel/office-scripts/introduction-to-office-scripts-in-excel) reprennent l'idée de la macro dans Microsoft 365. Vous enregistrez vos actions depuis l'onglet **Automatiser**, puis vous partagez le script avec vos collègues.

Vérifiez d'abord que l'onglet apparaît : il dépend de votre licence, et votre administrateur peut l'avoir désactivé.

Leur intérêt principal est de pouvoir [être lancés par Power Automate](https://learn.microsoft.com/fr-fr/office/dev/scripts/develop/power-automate-integration), donc sans que personne n'ouvre le fichier.

## 5. Un scénario, pour relier Excel au reste

Les quatre premières méthodes travaillent sur des données déjà dans Excel ou dans un fichier. Si quelqu'un recopie des emails, des formulaires ou des fiches CRM dans le tableau, le problème se situe avant Excel.

Un scénario Power Automate, [Make ou n8n](/automatisation-make-n8n/) règle ce cas :

1. une demande arrive par email ou par formulaire ;
2. le scénario en extrait le nom, la date et le montant ;
3. il ajoute une ligne au tableau ;
4. il prévient la bonne personne.

Le fichier doit être stocké en ligne, sur OneDrive ou SharePoint par exemple, pour que le scénario puisse y écrire.

## Peut-on automatiser Excel avec l'IA ?

Oui, surtout pour écrire à votre place. Un assistant comme ChatGPT, Claude ou Copilot propose une formule, une macro ou un script à partir d'une phrase. Donnez-lui le nom des colonnes et deux lignes d'exemple inventées, sans données de clients.

Testez le résultat sur une **copie** du fichier, et comparez les totaux avec ceux que vous obtenez à la main. Une formule fausse affiche un chiffre tout aussi net qu'une formule juste.

## Comment choisir

- Les calculs ne suivent pas les nouvelles lignes : **tableau et formules**.
- Vous nettoyez le même export chaque semaine : **Power Query**.
- Vous refaites les mêmes clics dans un fichier : **macro**, ou **script Office** si vous travaillez en ligne.
- Quelqu'un recopie des informations d'un autre outil : **scénario**.
- Plusieurs personnes modifient le fichier en même temps et se marchent dessus : Excel n'est plus le bon outil. Regardez un CRM, une base de données ou un logiciel métier.

Ce dernier cas revient souvent en atelier. Nous le détaillons dans [planifier un atelier sur Excel : jusqu'où ça tient](/blog/planifier-atelier-excel/).

## Par où commencer

Prenez le fichier que vous ouvrez le plus souvent et chronométrez une mise à jour complète. Si elle vous prend plus de dix minutes par semaine, essayez Power Query avant tout le reste.

Si vos chiffres viennent de plusieurs logiciels, lisez aussi [automatiser son reporting](/blog/automatiser-reporting/). Vous pouvez apporter votre fichier à l'[audit gratuit](/audit-gratuit/) : nous regardons ensemble ce qui peut être automatisé.
