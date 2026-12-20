"""Pages piliers du site (solutions, secteurs, audit).

Chaque entrée de HUBS devient /<slug>/. Les requêtes SEO visées par la page viennent
de tools/data/requetes.csv (colonne « Page cible ») : elles servent de contrôle de
couverture à chaque build, pas de texte à copier.

Texte : markdown en ligne accepté (**gras**, [lien](/url/)). Les apostrophes droites
et les espaces avant : ; ? ! sont corrigées automatiquement.
"""

HOME_LD = (
    '{"@context":"https://schema.org","@type":"ProfessionalService","name":"Croisia","url":"https://croisia.com/",'
    '"logo":"https://croisia.com/icon-192.png","image":"https://croisia.com/assets/img/og-image.png",'
    '"description":"Agence et consultants en automatisation et en IA pour PME : audit gratuit, automatisations Make et n8n, '
    'agents IA, création de sites web.","email":"contact@croisia.com","areaServed":{"@type":"Country","name":"France"},'
    '"knowsLanguage":"fr","founder":[{"@type":"Person","name":"Gabriel Praud"},{"@type":"Person","name":"Oscar Javelle"}],'
    '"serviceType":["Automatisation des processus","Agents IA","Création de sites web","Ordonnancement et planification d’atelier"]}'
)
HOME_HEAD_EXTRA = ""

FOOTER_ARTICLES = [
    "/blog/comment-automatiser-une-pme/",
    "/blog/exemples-automatisation-pme/",
    "/blog/make-vs-n8n-vs-zapier/",
    "/blog/prix-automatisation/",
]
HOME_ARTICLES = [
    "/blog/comment-automatiser-une-pme/",
    "/blog/exemples-automatisation-pme/",
    "/blog/make-vs-n8n-vs-zapier/",
]

SECTOR_STEPS = [
    ("Audit gratuit", "30 minutes en visio pour comprendre votre quotidien et repérer ce qui prend le plus de temps."),
    ("Devis sur mesure", "Un plan chiffré, chantier par chantier, avec le gain de temps estimé pour chacun."),
    ("Mise en place", "On branche vos outils actuels, on teste sur des cas réels, on forme vos équipes."),
    ("Suivi", "On mesure, on ajuste, et on ajoute les automatisations suivantes quand vous êtes prêts."),
]

HUBS = [
    # ====================================================================== SOLUTIONS
    {
        "slug": "automatisation-pme",
        "group": "solutions",
        "nav_label": "Automatisation PME",
        "nav_desc": "Fini la double saisie et les tâches répétitives",
        "card_title": "Automatisation pour PME",
        "card_text": "Devis, relances, reporting, CRM : vos outils reliés, vos tâches répétitives qui tournent seules.",
        "title": "Automatisation PME : automatiser son entreprise | Croisia",
        "description": "Automatisez les tâches répétitives de votre PME (devis, relances, reporting, CRM) sans changer vos outils. Audit gratuit de 30 minutes.",
        "eyebrow": "Automatisation pour PME",
        "h1": "Automatisation PME : automatiser son entreprise sans changer d'outils",
        "lede": "Croisia automatise les tâches répétitives de votre PME : devis, relances, facturation, reporting, CRM. "
                "On relie les logiciels que vous utilisez déjà, pour que votre équipe gagne du temps là où ça compte.",
        "points": ["Première automatisation en 1 à 2 semaines", "Vos outils actuels conservés", "Chiffrage chantier par chantier"],
        "blocks": [
            {"type": "pains", "eyebrow": "Le constat", "title": "Gagner du temps en entreprise : d'abord repérer où il part",
             "lede": "Ce n'est presque jamais un problème d'effort. C'est un problème d'outillage : les mêmes gestes, chaque semaine, à la main.",
             "items": [
                 ("La double saisie", "Un devis dans un tableur, la même info ressaisie dans le CRM, puis dans la facture. Chaque copie est une occasion d'erreur."),
                 ("Les relances oubliées", "Impayés, devis sans réponse, prospects à rappeler : tout dépend de la mémoire de quelqu'un."),
                 ("Le reporting du lundi matin", "Des chiffres rassemblés à la main dans trois fichiers, obsolètes dès qu'ils sont envoyés."),
                 ("Des outils qui ne se parlent pas", "Chaque logiciel fait bien son travail, mais personne ne fait le lien entre eux. Sauf vous."),
             ]},
            {"type": "cards", "tint": True, "eyebrow": "Ce qu'on automatise", "title": "Sept chantiers qui rapportent vite",
             "lede": "On commence par un chantier court et visible, pour que le gain soit mesurable avant d'aller plus loin.",
             "items": [
                 {"title": "Devis et factures", "text": "Pré-remplis depuis votre CRM, envoyés et archivés sans ressaisie.", "href": "/blog/automatiser-devis-factures/", "more": "Lire le guide"},
                 {"title": "Relances clients", "text": "Un scénario de relance poli et régulier, qui s'arrête dès que le client répond ou paie.", "href": "/blog/automatiser-relances-clients/", "more": "Lire le guide"},
                 {"title": "Reporting", "text": "Un tableau de bord alimenté automatiquement, livré chaque semaine.", "href": "/blog/automatiser-reporting/", "more": "Lire le guide"},
                 {"title": "Tâches administratives", "text": "Classement, saisie, notifications, validations : le travail de fond qui ne devrait pas vous occuper.", "href": "/blog/automatiser-taches-administratives/", "more": "Lire le guide"},
                 {"title": "Prospection commerciale", "text": "Sourcer, qualifier, relancer : les étapes répétitives passent en automatique.", "href": "/blog/automatiser-prospection/", "more": "Lire le guide"},
                 {"title": "CRM à jour", "text": "Chaque email, chaque appel, chaque devis remonte seul dans la bonne fiche.", "href": "/blog/automatisation-crm/", "more": "Lire le guide"},
                 {"title": "Emails de l'entreprise", "text": "Tri, accusés de réception, réponses types, transferts : la boîte mail qui se range seule.", "href": "/blog/automatisation-emails/", "more": "Lire le guide"},
             ]},
            {"type": "split", "eyebrow": "Logiciel ou intégration ?", "title": "Un logiciel d'automatisation pour PME, ou plutôt une couche qui relie vos logiciels ?",
             "md": "Dans la plupart des PME, il n'y a pas besoin d'un énième logiciel. Il y a besoin de **faire parler entre eux ceux qui existent déjà** : CRM, messagerie, facturation, tableurs, outils métier.\n\n"
                   "C'est l'intégration de logiciels d'entreprise par l'automatisation : des scénarios, construits avec des plateformes comme Make ou n8n, qui déplacent l'information d'un outil à l'autre au bon moment.\n\n"
                   "Vous gardez vos outils. On ne remplace un logiciel que s'il vous bloque vraiment, et jamais sans en avoir discuté. Pour comparer les plateformes, voir notre [comparatif Make, n8n et Zapier](/blog/make-vs-n8n-vs-zapier/).",
             "bullets": ["Pas de migration de données", "Vous restez propriétaire de vos automatisations", "Accès limités au strict nécessaire, révocables à tout moment", "Alertes en cas d'échec d'un scénario"],
             "meta": "Make · n8n · intégrations sur mesure"},
            {"type": "steps", "tint": True},
            {"type": "links", "title": "Aller plus loin dans l'automatisation", "slugs": ["automatisation-make-n8n", "agents-ia", "ia-pour-pme", "automatisation-toulouse"]},
            {"type": "articles", "title": "Guides pour automatiser votre PME", "max": 9},
            {"type": "cities", "service": "automatisation"},
            {"type": "faq"},
        ],
        "faq": [
            ("Que peut-on automatiser dans une PME ?",
             "Tout ce qui est répétitif et suit des règles : création de devis et de factures, relances, mise à jour du CRM, reporting, tri des emails, saisie de données entre deux logiciels. Si une personne refait les mêmes gestes chaque semaine, c'est un candidat."),
            ("Faut-il changer tous mes outils ?",
             "Non, c'est même l'inverse. Le principe est de faire parler entre eux les outils que vous utilisez déjà. On ne remplace un logiciel que s'il vous bloque vraiment."),
            ("Combien de temps avant de voir un résultat ?",
             "La première automatisation tourne généralement en une à deux semaines après l'audit. On commence par un chantier court et visible, pour que le gain soit mesurable."),
            ("Combien ça coûte ?",
             "L'audit est gratuit. Ensuite, un devis sur mesure, chantier par chantier, avec le gain de temps estimé en face de chaque ligne. Voir [combien coûte l'automatisation d'une entreprise](/blog/prix-automatisation/)."),
            ("Mon entreprise est-elle trop petite ?",
             "À partir du moment où au moins une personne répète les mêmes tâches chaque semaine, c'est utile. Le point idéal se situe entre 5 et 100 salariés."),
        ],
    },
    {
        "slug": "ia-pour-pme",
        "group": "solutions",
        "nav_label": "IA pour PME",
        "nav_desc": "Des cas d'usage concrets, sans jargon",
        "card_title": "IA pour PME",
        "card_text": "L'intelligence artificielle appliquée à vos tâches : rédiger, trier, extraire, retrouver l'information.",
        "title": "IA pour PME : cas d'usage concrets | Croisia",
        "description": "L'intelligence artificielle pour PME : rédaction, tri d'emails, extraction de documents, recherche interne. Des cas d'usage concrets et mesurables.",
        "eyebrow": "Intelligence artificielle pour PME",
        "h1": "IA pour PME : des usages concrets, pas de la science-fiction",
        "lede": "L'intelligence artificielle pour PME n'a rien d'un projet de laboratoire. Bien employée, elle rédige vos premières réponses, "
                "trie vos emails, lit vos documents et retrouve l'information, pendant que votre équipe se concentre sur le travail qui demande du jugement.",
        "points": ["Cas d'usage choisis sur votre quotidien", "Un humain valide ce qui compte", "Données maîtrisées, RGPD pris en compte"],
        "blocks": [
            {"type": "cards", "eyebrow": "Cas d'usage", "title": "Six usages de l'IA qui font gagner du temps aux PME",
             "items": [
                 {"title": "Rédiger des premières réponses", "text": "Réponses aux demandes entrantes, relances, comptes rendus : l'IA propose, vous validez en dix secondes."},
                 {"title": "Trier et classer les emails", "text": "Demande de devis, réclamation, facture : chaque message est reconnu et envoyé au bon endroit."},
                 {"title": "Extraire les données des documents", "text": "Factures, bons de commande, CV : les informations utiles sont lues et saisies à votre place."},
                 {"title": "Retrouver l'information", "text": "Poser une question en langage naturel à vos propres documents et obtenir la réponse, avec sa source."},
                 {"title": "Résumer et compte-rendre", "text": "Appels, réunions, entretiens : un résumé structuré, prêt à être classé dans le bon dossier."},
                 {"title": "Qualifier les demandes", "text": "Budget, urgence, service concerné : chaque prospect est évalué avant d'arriver sur le bureau d'un commercial.", "href": "/agents-ia/", "more": "Voir les agents IA"},
             ]},
            {"type": "split", "tint": True, "eyebrow": "Choisir", "title": "Par quel cas d'usage commencer ?",
             "md": "Le bon premier projet d'IA n'est pas le plus impressionnant. C'est celui qui coche ces quatre cases :",
             "bullets": ["Une tâche **répétitive**, faite souvent", "Un **volume** suffisant pour que le gain se voie", "Un **résultat vérifiable** par une personne en quelques secondes", "Une **erreur** qui ne coûte pas cher si elle passe inaperçue"],
             "meta": "L'audit gratuit sert précisément à classer vos tâches selon ces critères."},
            {"type": "prose", "eyebrow": "Garde-fous", "title": "L'IA en entreprise : ce qu'on met en place pour que ça reste fiable",
             "md": "Une IA peut se tromper. On le sait, donc on conçoit autour de cette réalité :\n\n"
                   "- **L'humain valide** tout ce qui engage l'entreprise (devis, réponse sensible, décision).\n"
                   "- **Les réponses s'appuient sur vos documents**, avec la source indiquée, plutôt que sur la mémoire du modèle.\n"
                   "- **Les données personnelles sont minimisées** et les accès documentés. Voir notre guide sur [l'IA conforme au RGPD en entreprise](/blog/ia-rgpd-entreprise/).\n"
                   "- **Chaque automatisation est journalisée**, avec une alerte quand quelque chose sort de l'ordinaire.\n\n"
                   "Pour aller plus loin sur les assistants qui répondent et qualifient à votre place, voir nos [agents IA](/agents-ia/). "
                   "Et pour un exemple où l'IA explique sans décider, voir notre [planificateur d'atelier pour l'industrie](/industrie/) : un algorithme calcule le planning, l'IA l'explique."},
            {"type": "steps", "tint": True},
            {"type": "links", "slugs": ["agents-ia", "automatisation-pme", "automatisation-make-n8n"]},
            {"type": "cities", "service": "ia"},
            {"type": "faq"},
        ],
        "faq": [
            ("L'intelligence artificielle est-elle adaptée à une petite entreprise ?",
             "Oui, parce que les usages utiles sont modestes et ciblés : rédiger, trier, extraire, résumer. Pas besoin d'équipe de data scientists ni d'infrastructure lourde."),
            ("L'IA va-t-elle remplacer mes collaborateurs ?",
             "Elle prend en charge les gestes répétitifs pour laisser du temps au travail à valeur ajoutée : relation client, conseil, décision. Un humain reste dans la boucle pour ce qui compte."),
            ("Mes données sont-elles envoyées à un service américain ?",
             "Ça dépend des outils choisis, et on le décide avec vous. On privilégie des solutions qui n'entraînent pas leurs modèles sur vos données et, quand c'est possible, un hébergement en Europe."),
            ("Quelle différence entre automatisation et IA ?",
             "L'automatisation exécute des règles fixes (si ceci, alors cela). L'IA traite ce qui est flou : un email mal écrit, un document scanné, une demande ambiguë. Les deux se combinent très bien."),
        ],
    },
    {
        "slug": "agents-ia",
        "group": "solutions",
        "nav_label": "Agents IA",
        "nav_desc": "Des assistants qui répondent et qualifient",
        "card_title": "Agents IA",
        "card_text": "Des assistants qui répondent, qualifient vos leads et rédigent à votre place, même quand vous êtes débordé.",
        "title": "Agents IA pour PME et entreprises | Croisia",
        "description": "Agents IA sur mesure pour PME : réponse immédiate, qualification de leads, chatbot et assistant interne. Déploiement encadré, garde-fous et suivi.",
        "eyebrow": "Agents IA sur mesure",
        "h1": "Agents IA pour PME : répondre, qualifier et rédiger à votre place",
        "lede": "Un agent IA pour PME est un assistant qui accomplit une tâche de bout en bout : lire une demande, la comprendre, "
                "consulter vos données et répondre ou agir. Croisia conçoit des agents IA pour entreprise, cadrés, testés et suivis.",
        "points": ["Réponse immédiate aux demandes entrantes", "Escalade vers un humain quand il le faut", "Périmètre et règles définis avec vous"],
        "blocks": [
            {"type": "cards", "eyebrow": "Ce qu'un agent peut faire", "title": "Quatre agents qui rendent service dès les premières semaines",
             "cols": 2,
             "items": [
                 {"title": "Agent de qualification de leads", "text": "Il répond à chaque demande entrante et pose les bonnes questions.",
                  "bullets": ["Budget, urgence, service concerné", "Fiche prête dans votre CRM", "Les demandes chaudes remontent en premier"]},
                 {"title": "Chatbot IA pour entreprise", "text": "Il répond aux questions fréquentes de vos clients, à toute heure.",
                  "bullets": ["Réponses fondées sur vos documents", "Aucune invention hors périmètre", "Passage de relais vers vous si besoin"]},
                 {"title": "Assistant IA d'entreprise", "text": "Un collègue numérique pour vos équipes.",
                  "bullets": ["Retrouve l'info dans vos documents", "Rédige les premières versions", "Prépare comptes rendus et synthèses"]},
                 {"title": "Agent de tri et de réponse", "text": "Il lit la boîte mail ou le support, classe, répond au simple et transmet le reste.",
                  "bullets": ["Classement par type de demande", "Réponses types personnalisées", "Rien ne reste sans réponse"]},
             ]},
            {"type": "table", "tint": True, "eyebrow": "Repères", "title": "Chatbot, automatisation ou agent : de quoi avez-vous besoin ?",
             "md": "| | Automatisation | Chatbot | Agent IA |\n|---|---|---|---|\n"
                   "| Principe | Exécute des règles fixes | Répond à des questions | Comprend, décide, agit |\n"
                   "| Bon pour | Tâches prévisibles | FAQ, premier contact | Demandes variées, multi-étapes |\n"
                   "| Exemple | Facture envoyée à la validation | « Quels sont vos horaires ? » | Qualifier un lead puis créer sa fiche |\n"
                   "| Risque | Faible, très prévisible | Moyen | À encadrer avec des garde-fous |\n\n"
                   "Un agent peut aussi préparer le travail d'un calcul plus lourd : dans notre [planificateur d'atelier](/industrie/), un agent IA met les données en forme et un algorithme calcule le planning."},
            {"type": "steps", "eyebrow": "Déploiement IA en entreprise", "title": "Comment on déploie un agent, sans mauvaise surprise",
             "lede": "Un déploiement IA en entreprise réussi tient plus à son cadrage qu'à la technologie.",
             "items": [
                 ("Cadrer le périmètre", "Ce que l'agent fait, ce qu'il ne fait jamais, et quand il passe la main à un humain."),
                 ("Le nourrir de vos données", "Vos documents, vos règles, votre ton. L'agent s'appuie sur vos sources, pas sur son imagination."),
                 ("Tester sur des cas réels", "Des centaines de demandes passées, rejouées pour mesurer la qualité avant toute mise en ligne."),
                 ("Lancer et suivre", "Mise en ligne progressive, journal des échanges, ajustements réguliers."),
             ]},
            {"type": "links", "tint": True, "slugs": ["ia-pour-pme", "automatisation-pme", "automatisation-make-n8n"]},
            {"type": "cities", "service": "agents"},
            {"type": "faq"},
        ],
        "faq": [
            ("Un agent IA peut-il se tromper ?",
             "Oui, comme n'importe quel collaborateur. C'est pourquoi on le limite à un périmètre précis, on l'ancre dans vos documents, on lui interdit d'improviser hors sujet et on prévoit une escalade vers un humain."),
            ("Quelle différence entre un chatbot IA et un agent IA ?",
             "Un chatbot répond à des questions. Un agent va plus loin : il peut enchaîner plusieurs étapes, par exemple lire un message, consulter un outil, créer une fiche et répondre."),
            ("Combien de temps pour mettre un agent en place ?",
             "Un premier agent sur un périmètre simple peut être en test en quelques semaines. Le temps dépend surtout de la qualité de vos documents de référence."),
            ("Où sont stockées mes données ?",
             "On le définit avec vous. Les accès sont limités au strict nécessaire, documentés et révocables. Voir [l'IA conforme au RGPD en entreprise](/blog/ia-rgpd-entreprise/)."),
            ("Un agent IA qualifie-t-il vraiment mes leads ?",
             "Il pose les questions que vos commerciaux posent toujours en premier (budget, délai, besoin) et classe la demande. Les décisions commerciales restent les vôtres."),
        ],
    },
    {
        "slug": "automatisation-make-n8n",
        "group": "solutions",
        "nav_label": "Make & n8n",
        "nav_desc": "Experts des plateformes d'automatisation",
        "card_title": "Expert Make et n8n",
        "card_text": "Des scénarios Make et n8n robustes, documentés et à vous, construits par des ingénieurs.",
        "title": "Expert Make et n8n : automatisation sur mesure | Croisia",
        "description": "Expert Make et expert n8n pour PME : scénarios d'automatisation robustes, documentés, supervisés. Vous restez propriétaire. Audit gratuit.",
        "eyebrow": "Make · n8n",
        "h1": "Expert Make et n8n : vos outils reliés, vos process automatisés",
        "lede": "Make et n8n sont les deux plateformes que nous utilisons au quotidien pour relier vos logiciels. "
                "Croisia conçoit des scénarios fiables, documentés et supervisés, dont vous restez propriétaire.",
        "service_type": "Automatisation Make et n8n",
        "points": ["Scénarios documentés", "Alertes en cas d'échec", "Comptes et accès à votre nom"],
        "blocks": [
            {"type": "cards", "eyebrow": "Pourquoi nous", "title": "Un expert Make ou n8n, ce n'est pas qu'un assembleur de blocs",
             "items": [
                 {"title": "Des scénarios conçus pour durer", "text": "Gestion des erreurs, nouvelles tentatives, journaux : un scénario qui plante en silence est pire que pas de scénario."},
                 {"title": "Une approche d'ingénieurs", "text": "On vient de l'aviation civile : on pense en flux, en cas limites et en sécurité avant de construire."},
                 {"title": "Vous restez propriétaire", "text": "Les comptes, les scénarios et la documentation sont à votre nom. Pas de dépendance cachée envers nous."},
             ]},
            {"type": "table", "tint": True, "eyebrow": "Choisir", "title": "Make ou n8n : lequel pour votre PME ?",
             "md": "| | Make | n8n |\n|---|---|---|\n"
                   "| Prise en main | Éditeur visuel très accessible | Plus technique, très flexible |\n"
                   "| Hébergement | Service en ligne | Service en ligne **ou auto-hébergé** |\n"
                   "| Idéal pour | Équipes qui veulent suivre et modifier elles-mêmes | Flux complexes, données sensibles, besoins sur mesure |\n"
                   "| Intégrations | Très large catalogue d'applications | Large catalogue + code personnalisé |\n\n"
                   "Le détail, avec Zapier en prime, est dans notre [comparatif Make, n8n et Zapier](/blog/make-vs-n8n-vs-zapier/). "
                   "Et si vous hésitez entre plusieurs plateformes, voir nos [outils d'automatisation pour PME](/blog/outils-automatisation-pme/)."},
            {"type": "split", "eyebrow": "Exemples", "title": "Ce que nous construisons avec Make et n8n",
             "md": "Chaque scénario part d'un déclencheur (un email reçu, une ligne ajoutée, un formulaire envoyé) et enchaîne les actions utiles, sans que personne n'ait à y penser.\n\n"
                   "Certains besoins dépassent un scénario : l'ordonnancement d'un atelier demande un vrai calcul. C'est l'objet de notre [planificateur-optimisateur pour l'industrie](/industrie/).",
             "bullets": ["Devis → CRM → facture, sans ressaisie", "Formulaire web → qualification → fiche CRM + notification", "Relances automatiques, avec arrêt dès la réponse", "Rapports hebdomadaires envoyés par email", "Synchronisation entre deux logiciels qui n'ont pas d'intégration native"]},
            {"type": "steps", "tint": True},
            {"type": "links", "slugs": ["automatisation-pme", "agents-ia", "ia-pour-pme"]},
            {"type": "articles", "title": "Pour choisir et comparer", "max": 3},
            {"type": "faq"},
        ],
        "faq": [
            ("Make ou n8n : lequel choisir ?",
             "Make est parfait si votre équipe veut comprendre et modifier ses scénarios elle-même. n8n est préférable pour les flux complexes ou si vous voulez héberger la plateforme vous-même. On vous conseille après l'audit."),
            ("Et Zapier ?",
             "Zapier est très simple, mais devient vite coûteux et limité dès que les flux se complexifient. Voir notre [comparatif](/blog/make-vs-n8n-vs-zapier/)."),
            ("Que se passe-t-il si un scénario plante ?",
             "Chaque scénario est conçu avec une gestion d'erreurs et une alerte. Vous êtes prévenu, et on corrige. Aucune donnée n'est perdue en silence."),
            ("À qui appartiennent les scénarios ?",
             "À vous. Les comptes sont créés à votre nom, la documentation vous est remise, et vous pouvez reprendre la main à tout moment."),
        ],
    },
    {
        "slug": "visibilite-web",
        "group": "solutions",
        "nav_label": "Visibilité web",
        "nav_desc": "Site vitrine, SEO, fiche Google",
        "card_title": "Visibilité web",
        "card_text": "Un site vitrine rapide, un référencement SEO sérieux et une fiche Google qui travaille pour vous.",
        "title": "Création de site vitrine PME et SEO | Croisia",
        "description": "Création de site vitrine pour PME et référencement SEO : site rapide, pages de conversion, fiche Google. Pour être trouvé par vos futurs clients.",
        "eyebrow": "Visibilité web",
        "h1": "Création de site vitrine PME et référencement SEO",
        "lede": "Vos futurs clients cherchent, trouvent un concurrent. Croisia crée des sites vitrines rapides et lisibles, "
                "et travaille leur référencement SEO pour que votre PME soit trouvée au bon moment.",
        "points": ["Site rapide et lisible", "Contenu pensé pour la conversion", "Suivi du référencement"],
        "blocks": [
            {"type": "cards", "eyebrow": "Ce qu'on fait", "title": "Trois piliers pour être trouvé, puis choisi",
             "items": [
                 {"title": "Site vitrine", "text": "Création de site vitrine pour PME : rapide, lisible sur mobile, avec des pages qui présentent clairement vos services."},
                 {"title": "Référencement SEO", "text": "Structure technique, contenus qui répondent aux vraies recherches de vos clients, maillage interne, suivi des positions."},
                 {"title": "Fiche Google", "text": "Une fiche Google entreprise complète, à jour, avec des avis qui rassurent.", "href": "/blog/fiche-google-entreprise/", "more": "Lire le guide"},
             ]},
            {"type": "split", "tint": True, "eyebrow": "Méthode", "title": "Un site qui sert votre activité, pas seulement votre image",
             "md": "Un site vitrine n'a de valeur que s'il amène des demandes. On part donc de **ce que cherchent vos clients**, puis on construit les pages qui répondent à ces recherches, avec un appel à l'action clair à chaque étape.\n\n"
                   "Côté technique : pages légères, structure propre, balises soignées. Côté contenu : un vocabulaire de vos clients, pas du jargon d'agence.",
             "bullets": ["Recherche des requêtes de vos clients", "Une page par offre, par secteur ou par besoin", "Mesure : positions, visites, demandes reçues"]},
            {"type": "prose", "eyebrow": "Résultat réel", "title": "Ce que ça donne",
             "md": "> « Une refonte de notre site et un vrai travail sur le référencement naturel : nous sommes passés d'environ 60 à près de 150 pages positionnées sur Google, et nous avons atteint la 2e place sur notre requête la plus stratégique. » **Pierre-Emmanuel Saliou**, dirigeant de Skaelia"},
            {"type": "steps"},
            {"type": "links", "tint": True, "slugs": ["automatisation-pme", "recrutement", "industrie"]},
            {"type": "articles", "max": 3},
            {"type": "faq"},
        ],
        "faq": [
            ("Combien de temps pour être bien référencé ?",
             "Le SEO est un travail de fond : comptez plusieurs mois pour voir des positions s'installer, plus vite sur des requêtes précises et locales. On vous donne des repères réalistes dès l'audit."),
            ("Faut-il un site neuf ou améliorer l'existant ?",
             "On regarde d'abord l'existant. Si la base est saine, on l'améliore. Si elle bloque le référencement ou la lecture mobile, on le refait proprement."),
            ("Pouvez-vous gérer ma fiche Google ?",
             "Oui : renseignement complet, catégories, photos, publications, réponses aux avis. Voir [comment optimiser votre fiche Google entreprise](/blog/fiche-google-entreprise/)."),
            ("Le site pourra-t-il s'automatiser aussi ?",
             "C'est tout l'intérêt : formulaire vers CRM, notification, réponse automatique, qualification par un [agent IA](/agents-ia/). La visibilité et l'automatisation se renforcent."),
        ],
    },
    # ======================================================================= SECTEURS
    {
        "slug": "recrutement",
        "photo": "/assets/img/cabinets-poignee-de-main.jpg",
        "photo_alt": "Deux professionnels en costume se serrent la main",
        "group": "secteurs",
        "nav_label": "Cabinets de recrutement",
        "nav_desc": "ATS, relances candidats, CV, entretiens",
        "card_title": "Cabinets de recrutement",
        "card_text": "Relances candidats, double saisie ATS, recherche dans votre base, comptes rendus : le temps rendu aux recruteurs.",
        "breadcrumb": "Cabinets de recrutement",
        "title": "Automatisation cabinet de recrutement et IA | Croisia",
        "description": "Automatisation et IA pour cabinets de recrutement : relances candidats, fin de la double saisie ATS, recherche dans la base, comptes rendus d'entretien.",
        "eyebrow": "Pour les cabinets de recrutement",
        "h1": "Automatisation cabinet de recrutement et IA",
        "lede": "Vos recruteurs devraient parler à des candidats et à des clients, pas ressaisir des CV. Croisia automatise les tâches "
                "administratives d'un cabinet de recrutement et branche l'IA là où elle fait gagner du temps.",
        "service_type": "Automatisation pour cabinets de recrutement",
        "points": ["Compatible avec votre ATS et votre CRM", "L'humain décide, l'IA prépare", "RGPD pris en compte dès la conception"],
        "blocks": [
            {"type": "pains", "eyebrow": "Le quotidien", "title": "Gagner du temps en cabinet de recrutement : où part-il ?",
             "items": [
                 ("Les mêmes données saisies deux fois", "Le CV arrive par email, puis il est recopié dans l'ATS. Chaque candidature coûte des minutes de saisie."),
                 ("Les relances candidats", "Accusés de réception, retours après entretien, rappels : tout le monde sait qu'il faut le faire, peu de cabinets y arrivent systématiquement."),
                 ("Une base de candidats qui dort", "Des milliers de profils déjà qualifiés, introuvables parce que la recherche par mots-clés ne retrouve pas les bons."),
                 ("Les plannings d'entretiens", "Des allers-retours d'emails pour caser un rendez-vous entre trois agendas."),
             ]},
            {"type": "cards", "tint": True, "eyebrow": "Ce qu'on met en place", "title": "Les automatisations qui comptent pour un cabinet de recrutement",
             "items": [
                 {"title": "Relances candidats automatiques", "text": "Chaque candidat reçoit un retour au bon moment, personnalisé, sans que le recruteur y pense.", "href": "/blog/automatiser-relances-candidats/", "more": "Lire le guide"},
                 {"title": "Fin de la double saisie ATS", "text": "Le CV reçu par email crée ou met à jour la fiche candidat, sans recopie.", "href": "/blog/double-saisie-ats/", "more": "Lire le guide"},
                 {"title": "Retrouver d'anciens candidats", "text": "Recherche sémantique dans votre base : décrivez le profil, retrouvez ceux qui y ressemblent.", "href": "/blog/retrouver-anciens-candidats/", "more": "Lire le guide"},
                 {"title": "Planification des entretiens", "text": "Le candidat choisit un créneau libre, l'invitation et les rappels partent seuls.", "href": "/blog/planification-entretiens/", "more": "Lire le guide"},
                 {"title": "Comptes rendus d'entretien", "text": "Notes ou enregistrement transformés en compte rendu structuré, que le recruteur relit et valide.", "href": "/blog/ia-comptes-rendus/", "more": "Lire le guide"},
                 {"title": "Prospection de clients", "text": "Veille sur les entreprises qui recrutent et séquences de relance cadrées.", "href": "/blog/prospection-cabinet-recrutement/", "more": "Lire le guide"},
             ]},
            {"type": "split", "eyebrow": "Votre outillage", "title": "Votre ATS reste en place, on le branche",
             "md": "Que vous travailliez avec T4S ou un autre ATS, l'enjeu est le même : **faire circuler l'information** entre la messagerie, l'agenda, l'ATS et la facturation, sans ressaisie.\n\n"
                   "Selon l'outil, la connexion passe par son API, ses webhooks, des imports ou des exports automatisés. On vérifie ce qui est possible pendant l'audit. Voir [l'intégration d'un ATS avec Make ou n8n](/blog/automatisation-ats/) et [l'automatisation avec T4S](/blog/t4s-automatisation/).",
             "bullets": ["CV reçus → fiche ATS", "Entretien planifié → agenda + relance", "Placement validé → facture", "Mission ouverte → alerte et matching"],
             "meta": "Make · n8n · API de votre ATS"},
            {"type": "prose", "eyebrow": "Données candidats", "title": "L'IA en recrutement et le RGPD",
             "md": "Les données de candidats sont sensibles et la réglementation les encadre. L'IA peut résumer, classer et rechercher, **mais elle ne doit pas décider seule** d'écarter un candidat. Un agent IA pour le recrutement prépare le travail, le recruteur décide. On conçoit donc des automatisations qui préparent le travail du recruteur, qui reste décisionnaire, avec des durées de conservation maîtrisées. Détails dans notre guide [IA en recrutement et RGPD](/blog/ia-recrutement-rgpd/)."},
            {"type": "cards", "tint": True, "title": "Votre cabinet est aussi une vitrine", "eyebrow": "Site web",
             "lede": "Un cabinet est jugé par deux publics : les entreprises qui recrutent et les candidats. Une refonte de site web de cabinet de recrutement doit parler aux deux.",
             "cols": 2,
             "items": [{"title": "Refonte de site pour cabinet", "text": "Pages par métier et par secteur, offres lisibles, formulaires reliés à votre ATS.", "href": "/visibilite-web/", "more": "Voir la visibilité web"},
                       {"title": "Facturation automatisée", "text": "Une facture créée au bon moment, avec les bonnes informations, dès qu'un placement est validé.", "href": "/blog/facturation-cabinet-recrutement/", "more": "Lire le guide"}]},
            {"type": "steps", "items": SECTOR_STEPS},
            {"type": "articles", "segment": "recrutement", "max": 9},
            {"type": "faq"},
        ],
        "faq": [
            ("Quels ATS pouvez-vous connecter ?",
             "Tout outil qui expose une API, des webhooks ou des imports automatisés. La faisabilité se vérifie pendant l'audit, avant tout engagement."),
            ("L'IA peut-elle présélectionner mes candidats ?",
             "Elle peut résumer un profil, extraire les compétences, rapprocher une candidature d'une mission. La décision d'écarter ou de retenir doit rester humaine, ce qui est aussi la meilleure pratique RGPD."),
            ("Comment gérez-vous les données des candidats ?",
             "Accès limités, durées de conservation définies avec vous, pas de réutilisation à d'autres fins. Voir [IA en recrutement et RGPD](/blog/ia-recrutement-rgpd/)."),
            ("Un cabinet de 5 personnes est-il concerné ?",
             "Oui : c'est souvent là que la double saisie et les relances pèsent le plus, puisqu'il n'y a pas d'assistant dédié."),
        ],
    },
    {
        "slug": "concessions-automobiles",
        "photo": "/assets/img/concessions-vente-voiture.jpg",
        "photo_alt": "Un conseiller serre la main d'une cliente dans un showroom automobile",
        "group": "secteurs",
        "nav_label": "Concessions automobiles",
        "nav_desc": "Sourcing VO, leads, relances, CRM",
        "card_title": "Concessions automobiles",
        "card_text": "Sourcing de véhicules d'occasion, qualification des leads, relances clients et reporting pour concessionnaires.",
        "breadcrumb": "Concessions automobiles",
        "title": "Automatisation concession auto et IA | Croisia",
        "description": "Automatisation et IA pour concessions automobiles : sourcing de véhicules d'occasion, qualification des leads, relances clients et suivi des commissions.",
        "eyebrow": "Pour les concessionnaires et marchands",
        "h1": "Automatisation concession auto et IA",
        "lede": "Trouver les bonnes affaires avant les autres, répondre vite à chaque lead, relancer sans oublier : "
                "Croisia automatise les tâches chronophages d'une concession automobile pour que vos équipes vendent plus et cherchent moins.",
        "service_type": "Automatisation pour concessions automobiles",
        "points": ["Complète votre logiciel existant", "Veille et alertes sur mesure", "Leads traités en quelques minutes"],
        "blocks": [
            {"type": "video", "file": "croisia-concessions-30s", "eyebrow": "En 30 secondes",
             "title": "Le CRM intelligent pour votre concession, en 30 secondes",
             "label": "Lire la vidéo du CRM pour concessions automobiles (30 secondes)",
             "caption": "Le CRM pour concessions automobiles en 30 secondes. Chiffres illustratifs.",
             "description": "Les demandes sont suivies et notées par une IA, le CRM les relie à votre stock, l'IA prépare, le vendeur valide et les relances suivent.",
             "date": "2026-12-20", "duration": "PT30S"},
            {"type": "pains", "eyebrow": "Le quotidien", "title": "Gagner du temps en concession automobile",
             "items": [
                 ("Le sourcing de véhicules d'occasion", "Des heures à parcourir les annonces pour dénicher les rares véhicules vraiment bien placés."),
                 ("Des leads qui refroidissent", "Une demande reçue un vendredi soir, rappelée le mardi : le client a déjà vu ailleurs."),
                 ("Les relances au bon moment", "Après un essai, un devis, ou à l'approche d'un entretien : tout repose sur la mémoire des vendeurs."),
                 ("Un reporting laborieux", "Ventes, commissions, stocks : des chiffres rassemblés à la main."),
             ]},
            {"type": "cards", "tint": True, "eyebrow": "Ce qu'on met en place", "title": "Un logiciel de concessionnaire automobile, ou des automatisations autour du vôtre ?",
             "lede": "On ne remplace pas votre logiciel métier : on le complète pour qu'il communique avec le reste et travaille pour vous.",
             "items": [
                 {"title": "Sourcing de véhicules d'occasion", "text": "Une veille continue des annonces correspondant à vos critères, avec alerte sur les opportunités.", "href": "/blog/veille-annonces-vehicules/", "more": "Lire le guide"},
                 {"title": "Trouver les bonnes affaires", "text": "Comparer chaque annonce au prix du marché pour faire remonter les écarts intéressants.", "href": "/blog/bonnes-affaires-vehicules-occasion/", "more": "Lire le guide"},
                 {"title": "Qualification des leads par agent IA", "text": "Un agent IA pour concessionnaire qualifie chaque demande (projet, budget, reprise, délai) avant son arrivée chez le vendeur.", "href": "/blog/leads-concession-automobile/", "more": "Lire le guide"},
                 {"title": "Relances clients", "text": "Suites d'essais, devis en attente, entretiens à venir : les bons messages partent au bon moment.", "href": "/blog/relances-concession-auto/", "more": "Lire le guide"},
                 {"title": "CRM automatisé", "text": "Chaque interaction remonte seule dans la bonne fiche. Fini les fiches incomplètes.", "href": "/blog/crm-concession-auto/", "more": "Lire le guide"},
                 {"title": "Commission des vendeurs et reporting", "text": "Calcul de la commission de chaque vendeur selon vos règles, et tableau de bord des ventes alimentés automatiquement."},
             ]},
            {"type": "split", "eyebrow": "Recherche de véhicules", "title": "Un logiciel de recherche de véhicules d'occasion pour concessionnaire, sur mesure",
             "md": "Les plateformes d'annonces proposent des alertes, mais chacune dans son coin. Notre approche rassemble vos sources, applique **vos** critères (marque, kilométrage, marge visée, distance) et fait remonter les annonces qui méritent un appel. Voir aussi notre [alternative au scraping d'annonces](/blog/veille-annonces-vehicules/).\n\n"
                   "Nous restons attentifs aux conditions d'utilisation de chaque source : on privilégie les flux et alertes autorisés.",
             "bullets": ["Critères définis par vous", "Comparaison au prix du marché", "Alerte immédiate (mail, message)", "Historique pour suivre les prix"]},
            {"type": "steps", "tint": True, "items": SECTOR_STEPS},
            {"type": "articles", "segment": "auto", "max": 9},
            {"type": "faq"},
        ],
        "faq": [
            ("Remplacez-vous notre logiciel de gestion de concession ?",
             "Non. On se branche à vos outils actuels (CRM, logiciel de gestion, messagerie, tableurs) et on automatise ce qui se passe entre eux."),
            ("Comment trouvez-vous les bonnes affaires de véhicules d'occasion ?",
             "On suit les annonces correspondant à vos critères et on les compare au marché pour repérer les écarts. Vous recevez une alerte sur les meilleures opportunités, avec les éléments pour décider vite."),
            ("Est-ce légal de surveiller des annonces ?",
             "Ça dépend des sources et de leurs conditions d'utilisation. On privilégie les alertes, flux et API autorisés, et on vous le dit clairement quand une source pose problème."),
            ("Les leads seront-ils vraiment traités plus vite ?",
             "Oui : la qualification démarre dès la réception, à toute heure, et le vendeur reçoit une fiche déjà renseignée."),
        ],
    },
    {
        "slug": "yachting",
        "photo": "/assets/img/yachting-yacht.jpg",
        "photo_alt": "Un yacht de luxe au mouillage dans une eau turquoise, vu du ciel",
        "group": "secteurs",
        "nav_label": "Yachting",
        "nav_desc": "Fiche client unique, priorités, relances",
        "card_title": "Yachting",
        "card_text": "Demandes centralisées, priorité calculée avec sa raison, relances qui partent seules : plus de temps pour vos clients.",
        "breadcrumb": "Yachting",
        "title": "Gestion clients et IA pour brokers yachting | Croisia",
        "description": "Brokers, agences de charter, gestionnaires de yachts : demandes centralisées, priorité calculée et expliquée, relances automatiques. Plus de temps client.",
        "eyebrow": "Pour les brokers et agences de charter",
        "h1": "Gestion des clients et scoring de priorité pour le yachting",
        "lede": "Dans le yachting, une relation se gagne au téléphone et sur le quai, pas dans une boîte mail. Croisia prend en charge le travail en amont "
                "(tri, qualification, relances, préparation) pour que vos brokers passent leur temps avec les clients qui comptent.",
        "service_type": "Gestion clients et scoring de priorité pour le yachting",
        "points": ["Une fiche par client, tous canaux réunis", "Chaque priorité affiche sa raison", "Le broker garde la relation"],
        "blocks": [
            {"type": "video", "file": "croisia-yachting-30s", "eyebrow": "En 30 secondes",
             "title": "Le CRM intelligent pour le yachting, en 30 secondes",
             "label": "Lire la vidéo du CRM pour le yachting (30 secondes)",
             "caption": "Le CRM pour le yachting en 30 secondes. Chiffres illustratifs.",
             "description": "Les demandes sont suivies et notées par une IA, le CRM les relie à votre flotte, l'IA prépare, le broker valide et les relances suivent.",
             "date": "2026-12-20", "duration": "PT30S"},
            {"type": "pains", "eyebrow": "Le quotidien", "title": "Où part le temps d'un broker ?",
             "lede": "Les demandes arrivent de partout, à toute heure, et toutes n'ont pas la même valeur. Les trier prend le temps qui manque ensuite aux clients.",
             "items": [
                 ("Des demandes éparpillées", "Un email, un message WhatsApp, un formulaire, une carte de visite du salon : la même personne écrit sur trois canaux."),
                 ("Tout traiter dans l'ordre d'arrivée", "La demande sérieuse pour la saison prochaine attend derrière dix questions de prix sans suite."),
                 ("Des relances qui dépendent de la mémoire", "Un client intéressé en mars, oublié en mai, parti chez un concurrent en juin."),
                 ("Des heures de préparation", "Retrouver l'historique, les dates, le budget, les préférences avant chaque appel."),
             ]},
            {"type": "steps", "tint": True, "eyebrow": "Comment ça marche", "title": "De la demande au rendez-vous",
             "lede": "Les tâches répétitives tournent seules. Les décisions et la relation restent chez vous.",
             "items": [
                 ("Centraliser", "Chaque demande, quel que soit le canal, rejoint une fiche client unique. Un doublon est signalé, et la fusion vous est proposée."),
                 ("Enrichir", "Historique, dates, budget, type de bateau, provenance : la fiche se complète. S'il manque une information, une question part au client."),
                 ("Prioriser", "Un score de priorité est calculé, avec sa raison en clair. S'il est incertain, il passe en revue humaine."),
                 ("Accompagner", "Priorité haute : votre broker appelle le jour même. Moyenne : une réponse est préparée et validée par vous. Basse : une relance part au bon moment."),
             ]},
            {"type": "cards", "eyebrow": "Ce qu'on met en place", "title": "Les automatisations utiles à un broker ou une agence de charter",
             "items": [
                 {"title": "Une fiche client unique", "text": "Emails, WhatsApp, formulaire du site, contacts de salon : tout rejoint la même fiche dans votre CRM."},
                 {"title": "Un score de priorité expliqué", "text": "« Dates précises, budget cohérent, client déjà venu » : la raison s'affiche à côté du score, vous pouvez la contester."},
                 {"title": "La liste du jour", "text": "Chaque matin, les demandes classées par priorité, avec ce qu'il faut savoir avant d'appeler."},
                 {"title": "Des réponses préparées", "text": "Pour les demandes courantes, une première réponse est rédigée dans votre ton. Vous la relisez avant l'envoi."},
                 {"title": "Des relances au bon moment", "text": "Un client qui n'a pas répondu reçoit un message poli, au bon moment, qui s'arrête dès qu'il répond."},
                 {"title": "Des rendez-vous sans allers-retours", "text": "Le client choisit un créneau libre dans votre calendrier, l'invitation et le rappel partent seuls."},
             ]},
            {"type": "split", "tint": True, "eyebrow": "Garde-fous", "title": "L'automatisation prépare, le broker décide",
             "md": "Un score de priorité n'est utile que s'il est compréhensible. Chaque score affiche **sa raison**, et vous pouvez toujours remonter une demande à la main.\n\n"
                   "Les critères du score (dates, budget, historique, provenance de la demande) sont définis **avec vous**, à partir de votre façon de travailler, et ajustés au fil de la saison.",
             "bullets": ["Aucune fusion de fiches sans votre validation", "Une information manquante devient une question au client, jamais une supposition",
                         "Score incertain : décision humaine", "Aucune réponse importante envoyée sans relecture", "Vos données clients restent les vôtres"]},
            {"type": "split", "reverse": True, "eyebrow": "Le résultat", "title": "Moins de travail en amont, plus de temps avec vos clients",
             "md": "Le temps passé à trier, recopier et relancer revient à ce qui fait la différence dans le yachting : **l'écoute, le conseil et la disponibilité**.\n\n"
                   "Vos brokers commencent la journée avec une liste claire, appellent en premier les demandes qui le méritent, et arrivent à chaque rendez-vous en connaissant déjà le client.",
             "bullets": ["Une liste du jour classée, avec la raison de chaque priorité", "Un historique complet avant chaque appel", "Des relances qui ne dépendent plus de la mémoire", "Des créneaux libérés pour les rendez-vous"]},
            {"type": "steps", "tint": True},
            {"type": "articles", "segment": "yachting", "max": 9},
            {"type": "links", "slugs": ["agents-ia", "automatisation-pme", "automatisation-make-n8n"]},
            {"type": "faq"},
        ],
        "faq": [
            ("Faut-il changer de CRM ?",
             "Non. On relie les outils que vous utilisez déjà : CRM, boîte mail, calendrier, formulaire du site. Si vous n'avez pas de CRM, on vous aide à en choisir un simple."),
            ("Comment le score de priorité est-il calculé ?",
             "À partir de critères définis avec vous : précision des dates, budget, historique du client, provenance de la demande. Chaque score affiche sa raison, et un score incertain passe en revue humaine."),
            ("Les messages WhatsApp peuvent-ils être pris en compte ?",
             "Oui, quand votre usage le permet : un compte WhatsApp Business peut alimenter la fiche client. On regarde ensemble votre configuration pendant l'audit."),
            ("Les clients reçoivent-ils des messages automatiques ?",
             "Seulement ceux que vous avez validés : accusés de réception, questions sur une information manquante, relances. Les réponses importantes sont relues par un broker avant l'envoi."),
            ("Et pendant la haute saison ?",
             "C'est là que l'automatisation sert le plus : les demandes sont triées en continu, et vos brokers se concentrent sur les appels et les clients à bord."),
        ],
    },
    {
        "slug": "industrie",
        "photo": "/assets/img/industrie-atelier.jpg",
        "photo_alt": "Un technicien en gilet haute visibilité règle une ligne de production industrielle",
        "og_image": "/assets/img/og-industrie.png",
        "group": "secteurs",
        "nav_label": "Industrie",
        "nav_desc": "Planificateur-optimisateur d'atelier",
        "card_title": "Industrie",
        "card_text": "Un agent IA met vos données en forme. Un algorithme calcule le planning. L'IA explique, vous ajustez, il recalcule.",
        "breadcrumb": "Industrie",
        "title": "Planificateur d'atelier avec IA pour PME industrielles",
        "description": "Un agent IA structure vos données, un algorithme calcule le planning, l'IA explique et vous ajustez. Planning d'atelier réaliste, branché à votre ERP.",
        "eyebrow": "Pour les ateliers de production",
        "h1": "Le planificateur-optimisateur pour votre atelier",
        "lede": "Un agent IA met vos données en forme. Un algorithme calcule le planning en respectant vos contraintes. "
                "L'IA vous explique ses choix, vous ajustez, le calcul est refait. Pour les ateliers de production de 20 à 500 salariés.",
        "service_type": "Ordonnancement et planification d'atelier",
        "cta": "Parlons de votre atelier",
        "cta_href": "/audit-gratuit/?secteur=industrie#contact",
        "secondary": ("Votre planning est-il fragile ? Faites le test", "#auto-test"),
        "note": "30 minutes en visio, sans engagement",
        "points": ["Branché en lecture seule sur votre ERP", "Rien ne part à l'atelier sans validation",
                   "Vous gardez votre planning actuel tant que vous n'êtes pas convaincu"],
        "home_video": {
            "file": "croisia-planificateur-30s", "label": "Lire la vidéo du planificateur-optimisateur (30 secondes)",
            "caption": "Le planificateur-optimisateur en 30 secondes. Chiffres illustratifs."},
        "cta_title": "Parlons de votre atelier",
        "cta_text": "En 30 minutes, on regarde comment vous planifiez aujourd'hui et on vous dit ce qu'un moteur d'ordonnancement changerait chez vous.",
        "band": {"label": "Parlons de votre atelier", "href": "/audit-gratuit/?secteur=industrie#contact",
                 "note": "30 minutes en visio, sans engagement"},
        "blocks": [
            {"type": "video", "file": "croisia-planificateur-30s", "eyebrow": "En 30 secondes",
             "title": "Le planificateur-optimisateur, en une boucle",
             "label": "Lire la vidéo du planificateur-optimisateur (30 secondes)",
             "caption": "Le planificateur-optimisateur en 30 secondes. Chiffres illustratifs.",
             "description": "Un agent IA met les données de l'atelier en forme, un algorithme calcule le planning, l'IA explique et le planificateur ajuste.",
             "date": "2026-12-15", "duration": "PT30S"},
            {"type": "pains", "eyebrow": "Le quotidien", "title": "Planifier un atelier : où part le temps ?",
             "lede": "Le planning de production est juste le lundi matin. Le mardi, une machine s'arrête, une matière arrive en retard, un client appelle.",
             "items": [
                 ("Un planning qui casse à la première panne", "Une machine s'arrête, une matière manque, un opérateur est absent : tout ce qui suit est à revoir."),
                 ("Des heures pour le refaire", "Le planning d'atelier se reconstruit à la main, dans Excel ou au tableau, pendant que la production attend."),
                 ("Des délais promis à l'aveugle", "« Quand pouvez-vous livrer ? » La réponse dépend de l'expérience de quelqu'un, pas de la charge réelle de l'atelier."),
                 ("Des retards difficiles à expliquer", "On sait qu'une commande est en retard, rarement pourquoi : machine saturée, matière attendue, contrôle en attente."),
             ]},
            {"type": "steps", "tint": True, "eyebrow": "Comment ça marche", "title": "Trois temps, puis la boucle recommence",
             "lede": "Le planning n'est pas généré par l'IA. Chacun fait ce qu'il sait faire.",
             "items": [
                 ("Vos données, mises en forme", "Fichiers Excel, exports ERP, notes libres : un agent IA les transforme en machines, opérateurs, commandes, matières."),
                 ("Un algorithme calcule", "Un algorithme d'optimisation calcule le planning en respectant vos contraintes. C'est un planning sous contraintes, pas une suggestion."),
                 ("L'IA explique, vous ajustez", "Elle explique les choix et demande les contraintes oubliées. Vous ajustez, le calcul est refait."),
             ]},
            {"type": "cards", "eyebrow": "Ce que vous obtenez", "title": "Un moteur d'ordonnancement d'atelier, branché à votre ERP",
             "lede": "Machines, main-d'œuvre, livraisons, achats et approvisionnements, contrôle qualité : tout est pris en compte dans le même calcul.",
             "items": [
                 {"title": "Un planning d'atelier réaliste", "text": "Un planning qui respecte vos contraintes : capacités des machines, compétences, temps de réglage, matières disponibles."},
                 {"title": "La replanification après une panne", "text": "Vous déclarez l'aléa, vous voyez l'impact, vous confirmez : le planning est recalculé. Ce qui est déjà en cours ou lancé reste figé."},
                 {"title": "L'explication des retards", "text": "Chaque retard a sa cause affichée : machine saturée, matière attendue, contrôle en attente. Un clic sur « Pourquoi ? » suffit."},
                 {"title": "Des simulations « et si »", "text": "Une urgence, une absence, une commande avancée : l'effet est calculé sur une copie, vous comparez avant de décider."},
                 {"title": "La liste du jour à chaque poste", "text": "Chaque poste d'atelier affiche la liste du jour, lisible à un mètre, utilisable avec des gants, consultable même si le réseau tombe. "
                                                                    "Le chef d'équipe déclare pannes et avancements en une phrase ; le planificateur voit l'impact avant de confirmer."},
                 {"title": "Des dates et un suivi pour la direction", "text": "Une date calculée à partir de la charge prévue de l'atelier et de vos règles. Un suivi des délais et des retards pour la direction, avec un rapport hebdomadaire."},
             ]},
            {"type": "cards", "tint": True, "cols": 2, "eyebrow": "Une journée type", "title": "Ce que fait le planificateur, du matin au soir",
             "items": [
                 {"title": "7 h 30 · Le résumé du matin", "text": "Trois points au plus : ce qui a bougé depuis hier, ce qui menace une livraison, ce qui attend une décision."},
                 {"title": "7 h 45 · Ajuster", "text": "Vous déplacez un OF, vous testez un « et si », vous comparez deux versions du planning."},
                 {"title": "8 h · Publier", "text": "Une seule version publiée part vers les postes. Le brouillon reste chez vous jusqu'à ce que vous le validiez."},
                 {"title": "Dans la journée · Déclarer", "text": "Les chefs d'équipe déclarent les aléas en une phrase ; l'atelier lit sa liste du jour, à jour."},
             ]},
            {"type": "split", "id": "panne", "eyebrow": "Une panne, racontée", "title": "10 h 05 : une machine s'arrête",
             "md": "Le chef d'équipe écrit, comme il le dirait : **« Tour 2 en panne depuis 10 h, fin jeudi 14 h. »**\n\n"
                   "L'impact s'affiche avant toute modification : 7 opérations à déplacer, 2 OF qui passeraient en retard. "
                   "Le planificateur confirme. Le planning est recalculé ; l'avant et l'après s'affichent côte à côte, avec la cause de chaque retard. "
                   "Il publie, et les postes concernés reçoivent leur nouvelle liste.\n\n"
                   "C'est la replanification après une panne, sans repartir d'une feuille blanche.",
             "bullets": ["La panne est déclarée en une phrase", "L'impact est visible avant de confirmer", "Avant et après comparés, causes affichées", "Ce qui est déjà lancé reste figé", "Publication vers les postes concernés"],
             "meta": "Données illustratives."},
            {"type": "gantt", "eyebrow": "Exemple", "title": "Le planning après la panne du Tour 2",
             "lede": "Les opérations déplacées sont en bleu. La livraison en retard affiche sa cause : la machine arrêtée."},
            {"type": "split", "tint": True, "reverse": True, "eyebrow": "Une urgence, racontée", "title": "Un client veut l'OF 2250 pour mardi",
             "md": "Avant de dire oui, vous voulez savoir ce que ça coûte. L'urgence est calculée **sur une copie** du planning : "
                   "quels OF glissent, de combien, lesquels passeraient en retard.\n\n"
                   "Vous comparez les deux versions et vous décidez. Si vous acceptez, la copie devient le planning publié. "
                   "Sinon, rien ne change. **Jamais d'insertion silencieuse.**",
             "bullets": ["Calcul sur une copie, pas sur le planning publié", "Les OF qui glissent, et de combien", "Vous gardez la décision"],
             "meta": "Données illustratives."},
            {"type": "cards", "eyebrow": "Au quotidien", "title": "Ce que vous voyez, ce que vous gardez en main",
             "items": [
                 {"title": "Vos règles, en français", "text": "« Pas d'acier le vendredi sur cette machine », « ce poste n'est pas disponible la nuit », « cette commande passe en priorité ». "
                                                             "Chaque règle est validée par le responsable concerné."},
                 {"title": "Ce qu'on ne sait pas se voit", "text": "Un temps de réglage manquant, une gamme incomplète : la donnée absente est signalée, jamais remplacée par un zéro silencieux."},
                 {"title": "Rien ne s'écrit sans aperçu", "text": "Chaque changement passe par un aperçu et une confirmation. Une seule version est publiée ; le brouillon et la version publiée affichent leur âge."},
                 {"title": "« Pourquoi ? » à chaque décision", "text": "Un clic sur une opération explique sa place : contrainte, priorité, matière attendue, machine occupée."},
                 {"title": "Le journal des modifications", "text": "Qui a changé quoi, quand, et pour quelle raison. Utile le lendemain, et le jour où un client pose la question."},
                 {"title": "Blocages qualité", "text": "Un lot bloqué au contrôle qualité bloque la suite dans le planning, jusqu'à sa levée."},
                 {"title": "Achats et matières", "text": "Une opération ne démarre pas avant l'arrivée de sa matière. Un retard fournisseur se répercute dans le calcul."},
                 {"title": "Exports", "text": "Le planning en Excel, la liste du jour en PDF par machine, la comparaison avant et après une replanification."},
                 {"title": "L'IA est une porte, pas un mur", "text": "Chaque action existe aussi en bouton. Si l'assistant ne répond pas, le planning publié reste consultable et exportable."},
             ]},
            {"type": "table", "tint": True, "eyebrow": "Qui voit quoi", "title": "Chacun son écran, selon son rôle",
             "md": "| Rôle | Ce qu'il voit | Ce qu'il fait |\n|---|---|---|\n"
                   "| Planificateur | Tout le planning, brouillon et version publiée | Prépare, simule, compare, publie |\n"
                   "| Chef d'atelier ou d'équipe | Le planning de son secteur | Déclare pannes, aléas et avancements |\n"
                   "| Poste de travail | La liste du jour, en lecture | Consulte, même hors réseau |\n"
                   "| Qualité | Les lots en contrôle | Bloque et lève les blocages |\n"
                   "| Direction | Délais, retards et causes | Lit le rapport hebdomadaire |\n\n"
                   "Un même compte peut cumuler plusieurs rôles. **Pas de suivi individuel** : la charge se montre par compétence et par équipe."},
            {"type": "split", "eyebrow": "Vos données, votre contrôle", "title": "Le planning passe par vous, pas par la machine",
             "md": "Le planificateur-optimisateur se branche **en lecture seule** sur votre ERP : il lit, il n'écrit pas. "
                   "Le retour vers l'ERP se fait uniquement par fichier, quand vous le décidez.\n\n"
                   "Avant tout passage par l'IA, les noms des clients et des opérateurs sont remplacés par des codes, et l'IA ne reçoit que ce dont elle a besoin.",
             "bullets": ["ERP en lecture seule, retour uniquement par fichier", "Validation humaine avant chaque publication",
                         "Noms des clients et des opérateurs remplacés par des codes avant l'IA",
                         "Vos données n'entraînent aucun modèle pour un autre client",
                         "Accès de l'équipe Croisia limités, nominatifs et tracés",
                         "Export complet de vos données à la fin du contrat",
                         "Si un composant tombe, la dernière version publiée reste consultable"]},
            {"type": "cards", "tint": True, "cols": 2, "eyebrow": "Installation", "title": "Chez vous ou hébergé",
             "lede": "Mêmes fonctions et mêmes garde-fous dans les deux cas.",
             "items": [
                 {"title": "Installé chez vous", "text": "Sur un serveur de votre site, avec ou sans connexion à internet. Vos données ne quittent pas l'usine : "
                                                         "une option pensée pour les ateliers aux exigences fortes, comme l'aéronautique ou la défense."},
                 {"title": "Hébergé en France", "text": "Vous déposez vos fichiers, ou une petite passerelle lit vos données en lecture seule. Rien à installer sur vos postes."},
             ]},
            {"type": "cards", "eyebrow": "Ce que ça remplace", "title": "Sortir d'Excel, sans tout jeter",
             "items": [
                 {"title": "Le fichier Excel", "text": "Vos fichiers restent une source de données. Le calcul et la replanification, eux, ne se font plus à la main.",
                  "href": "/blog/planifier-atelier-excel/", "more": "Planifier sur Excel : jusqu'où ça tient"},
                 {"title": "Le tableau blanc", "text": "La vue d'ensemble reste, mais à jour : chaque poste voit sa liste, la direction voit les délais."},
                 {"title": "Le planning de l'ERP", "text": "Votre ERP reste la référence pour les commandes et les stocks. Le planificateur en tire un planning réaliste et lui renvoie un fichier."},
             ]},
            {"type": "steps", "tint": True, "eyebrow": "Mise en place", "title": "Six étapes, sans bascule forcée",
             "lede": "Vous gardez votre planning actuel tant que vous n'êtes pas convaincu.",
             "items": [
                 ("Échange", "Sur votre façon de planifier : qui décide, avec quels outils, quelles règles."),
                 ("Branchement et rapport", "Lecture de vos données et rapport de qualité : on vous montre l'état réel de vos données dès le premier jour."),
                 ("Vos règles", "Écrites avec vous, en français, et validées par leurs propriétaires."),
                 ("Marche en parallèle", "Votre planning actuel continue. Chaque jour, on compare sur des situations vécues : panne, urgence, retard matière."),
                 ("Bascule", "Décidée par votre planificateur, quand il est prêt. Formation courte, par rôle."),
                 ("Suivi renforcé", "Les premières semaines, on ajuste les règles et l'affichage avec vos équipes."),
             ]},
            {"type": "split", "id": "diagnostic", "eyebrow": "Diagnostic gratuit", "title": "Diagnostic de planification d'atelier",
             "md": "En 30 minutes, on regarde comment vous planifiez aujourd'hui et on vous dit ce qu'un moteur d'ordonnancement changerait chez vous, sans engagement.\n\n"
                   "Vous recevez ensuite une page, que vous gardez même si on ne travaille pas ensemble.\n\n"
                   "[Parlons de votre atelier →](/audit-gratuit/?secteur=industrie#contact)",
             "bullets": ["La carte de votre façon de planifier", "Les données nécessaires et leur source : ERP, Excel ou à saisir",
                         "Trois situations vécues (panne, urgence, retard matière) à rejouer en marche en parallèle", "Les questions encore ouvertes"],
             "meta": "Une page de synthèse, sans chiffre de gain promis."},
            {"type": "quiz", "id": "auto-test", "eyebrow": "Auto-test", "title": "Votre planning est-il fragile ?",
             "lede": "Huit questions, une minute. Répondez honnêtement : personne d'autre que vous ne verra les réponses.",
             "questions": [
                 "Refaites-vous le planning à la main après chaque panne ?",
                 "Pour répondre « quand peut-on livrer ? », devez-vous reconstruire le planning ?",
                 "Le savoir-faire de planification est-il dans la tête d'une seule personne ?",
                 "Planifiez-vous sur Excel ?",
                 "Les retards sont-ils difficiles à expliquer au client ?",
                 "Les temps de réglage pèsent-ils sur votre charge ?",
                 "Une absence peut-elle casser la semaine ?",
                 "Votre ERP vous donne-t-il des dates auxquelles personne ne croit ?",
             ],
             "results": [
                 (0, "**Votre planning tient plutôt bien.** Le diagnostic peut confirmer où se trouvent vos marges, et ce qui casserait en premier.\n\n"
                     "[Parlons de votre atelier →](/audit-gratuit/?secteur=industrie#contact)"),
                 (3, "**Votre planning a des points fragiles.** Il tient tant que rien ne bouge, et vous coûte du temps dès qu'un aléa arrive. "
                     "C'est exactement ce que le diagnostic regarde.\n\n[Parlons de votre atelier →](/audit-gratuit/?secteur=industrie#contact)"),
                 (6, "**Votre planning repose sur des reconstructions à la main.** Chaque aléa se paie en heures et en délais incertains. "
                     "Trente minutes suffisent pour voir ce qu'un moteur d'ordonnancement changerait chez vous.\n\n"
                     "[Parlons de votre atelier →](/audit-gratuit/?secteur=industrie#contact)"),
             ]},
            {"type": "articles", "segment": "industrie", "max": 6, "title": "Guides sur l'ordonnancement d'atelier"},
            {"type": "faq"},
        ],
        "faq": [
            ("Quelle différence entre planification et ordonnancement ?",
             "La planification de production décide quoi produire et en quelle quantité sur les semaines à venir. L'ordonnancement d'atelier décide qui fait quoi, sur quelle machine, dans quel ordre et à quelle heure. "
             "Le planificateur-optimisateur travaille sur l'ordonnancement, à partir de votre plan. Voir [ordonnancement ou planification : quelle différence](/blog/ordonnancement-ou-planification/)."),
            ("L'IA calcule-t-elle le planning ?",
             "Non. Le planning est calculé par un algorithme, pas par l'IA. L'IA met vos données en forme, explique les choix et vous aide à formuler vos règles."),
            ("L'IA va-t-elle décider à ma place ?",
             "Non. Rien n'est publié sans votre validation. Vous voyez l'impact de chaque changement avant de confirmer, et vous pouvez toujours refuser."),
            ("Faut-il changer d'ERP ?",
             "Non. Le planificateur se branche en lecture seule sur votre ERP ou votre GPAO, qui reste la référence pour les commandes et les stocks."),
            ("Quels ERP peut-on connecter ?",
             "Tout ERP capable d'exporter ses données en fichier ou de donner une vue en lecture seule."),
            ("Peut-on rester sur Excel ?",
             "Oui. Vos fichiers Excel peuvent rester une source de données : l'agent IA les lit et les met en forme. Ce qui change, c'est que le calcul et la replanification ne se font plus à la main."),
            ("Nos données sont incomplètes : est-ce bloquant ?",
             "Non. On vous montre l'état réel de vos données dès le premier jour, dans un rapport de qualité. Ce qui manque est signalé, jamais remplacé en silence, et on complète ensemble ce qui compte."),
            ("Mes données partent-elles chez un tiers ?",
             "Installé chez vous, rien ne quitte l'usine. Hébergé, les données restent en France. Dans les deux cas, les noms des clients et des opérateurs sont remplacés par des codes avant tout passage par l'IA."),
            ("Où est installé l'outil ?",
             "Au choix : sur un serveur de votre site, avec ou sans connexion à internet, ou hébergé en France. Les fonctions et les garde-fous sont les mêmes."),
            ("Et mon CSE ?",
             "L'outil ne fait pas de suivi individuel : la charge se montre par compétence et par équipe. Nous pouvons présenter l'outil à vos représentants du personnel avec vous."),
            ("Et si je ne veux pas de l'IA ?",
             "Chaque action existe aussi en bouton. Vous pouvez travailler sans l'assistant, et si celui-ci ne répond pas, le planning publié reste consultable et exportable."),
            ("Combien de temps pour un premier essai sur nos données ?",
             "Quelques semaines, selon la qualité des données. Votre planning actuel continue pendant ce temps : on compare en parallèle, sur des situations vécues."),
            ("Faut-il un planificateur expert pour l'utiliser ?",
             "Non. L'outil est pensé pour la personne qui fait le planning aujourd'hui, avec son vocabulaire : OF, gamme, réglage, poste. La formation est courte et se fait par rôle."),
        ],
    },
    {
        "slug": "audit-gratuit",
        "group": "conversion",
        "nav_label": "Audit gratuit",
        "nav_desc": "30 minutes pour repérer ce qui s'automatise",
        "card_title": "Audit gratuit",
        "card_text": "30 minutes en visio pour repérer ce qui peut être automatisé chez vous.",
        "title": "Audit d'automatisation gratuit pour PME | Croisia",
        "description": "Audit d'automatisation gratuit : 30 minutes en visio pour repérer les tâches à automatiser dans votre entreprise. Sans engagement, réponse sous 24 h.",
        "eyebrow": "Audit gratuit et sans engagement",
        "h1": "Audit d'automatisation gratuit : 30 minutes pour repérer ce qui peut l'être",
        "lede": "Un audit IA pour entreprise, sans jargon et sans engagement : on identifie ensemble les tâches qui vous coûtent le plus d'heures, "
                "et on vous dit ce qui peut être automatisé, avec quels outils, pour quel gain.",
        "cta": "Remplir le formulaire",
        "cta_href": "#contact",
        "points": ["30 minutes en visio", "Sans préparation", "Réponse sous 24 h"],
        "blocks": [
            {"type": "steps", "eyebrow": "Déroulé", "title": "Ce qui se passe, concrètement",
             "lede": "Un audit, trois temps. Rien à préparer.",
             "items": [
                 ("Vous décrivez", "Par le formulaire ci-dessous, en une phrase : la tâche qui vous coûte le plus de temps."),
                 ("On échange 30 minutes", "En visio, on passe en revue vos outils, vos tâches répétitives et vos priorités."),
                 ("Vous recevez une liste priorisée", "Ce qui peut être automatisé, avec quels outils, et le gain de temps estimé pour chaque point."),
             ]},
            {"type": "split", "tint": True, "eyebrow": "Livrable", "title": "Ce que vous recevez à l'issue de l'audit",
             "md": "Une liste claire, classée par rapport gain/effort. Vous pouvez en faire ce que vous voulez : la mettre en œuvre avec nous, avec vos équipes, ou l'oublier. **Aucune relance commerciale.**",
             "bullets": ["Les tâches à automatiser, classées par priorité", "Les outils concernés et ce qu'on peut brancher", "Le gain de temps estimé, tâche par tâche", "Une idée du coût et du délai avant tout devis"]},
            {"type": "form", "eyebrow": "Contact", "title": "Prêt à gagner du temps **dès ce mois-ci** ?",
             "lede": "Décrivez-nous la tâche qui vous coûte le plus d'heures. On vous répond sous 24 h avec une première piste, même si on ne travaille pas ensemble.",
             "bullets": ["30 minutes en visio, sans préparation", "Une liste priorisée de ce qui peut être automatisé", "Aucun engagement, aucune relance commerciale"],
             "variants": {"industrie": {
                 "eyebrow": "Industrie", "title": "Diagnostic de planification d'atelier",
                 "lede": "En 30 minutes, on regarde comment vous planifiez aujourd'hui et on vous dit ce qu'un moteur d'ordonnancement changerait chez vous, sans engagement.",
                 "bullets": ["30 minutes en visio, sans préparation", "Une page de synthèse : votre façon de planifier, les données utiles, trois situations à rejouer",
                             "Aucun nom de client demandé"]}}},
            {"type": "faq", "title": "Questions sur l'audit"},
        ],
        "faq": [
            ("L'audit est-il vraiment gratuit ?",
             "Oui, sans condition et sans engagement. C'est notre façon de montrer ce qu'on sait faire, et de vous donner une vision utile même si vous décidez de ne pas continuer avec nous."),
            ("Que dois-je préparer ?",
             "Rien. Pensez simplement à la tâche qui vous fait perdre le plus de temps, et aux outils que vous utilisez. On construit le reste ensemble."),
            ("Quelles entreprises sont concernées ?",
             "Les PME à partir du moment où au moins une personne répète les mêmes tâches chaque semaine. Nous avons une expérience particulière auprès des cabinets de recrutement et des concessions automobiles, et développons un [planificateur-optimisateur pour l'industrie](/industrie/)."),
            ("Et après l'audit ?",
             "Vous recevez un devis sur mesure, chantier par chantier, si vous le souhaitez. Vous choisissez ce que vous lancez, et vous pouvez commencer par une seule automatisation."),
            ("Mes données restent-elles confidentielles ?",
             "Oui. Vous n'avez rien à transmettre de sensible pour l'audit, et nous ne réutilisons pas vos informations à d'autres fins."),
        ],
    },
]


# Guide « automatisation à Toulouse » : page de la ville (groupe « villes »), qui répond aussi aux requêtes
# générales. L'ancienne page /automatisation-pme-toulouse/ redirige ici (doublon retiré).
TOULOUSE_GUIDE = {
    "slug": "automatisation-toulouse",
    "group": "villes",
    "city": "toulouse",
    "photo": "/assets/img/villes/toulouse.webp",
    "photo_alt": "Vue de Toulouse",
    "area": "Toulouse",
    "nav_label": "Toulouse",
    "breadcrumb": "Automatisation à Toulouse",
    "card_title": "Automatisation à Toulouse : guide pour les PME",
    "card_text": "Ce qu'on peut automatiser, comment choisir les outils et par où commencer, avec le contexte toulousain.",
    "service_type": "Automatisation pour PME à Toulouse",
    "title": "Automatisation à Toulouse : guide pour les PME | Croisia",
    "description": "Automatiser une PME à Toulouse : tâches à automatiser, choix des outils, méthode en 4 étapes et questions fréquentes. Audit gratuit en visio.",
    "eyebrow": "Guide local · Toulouse",
    "h1": "Automatisation à Toulouse : par où commencer pour une PME",
    "lede": "Devis, relances, reporting, saisie entre logiciels : les tâches répétitives coûtent des heures à la plupart des PME toulousaines. "
            "Ce guide explique ce qu'on peut automatiser, comment choisir les outils et comment démarrer sans projet lourd.",
    "points": ["Guide pratique pour dirigeants", "Vos outils actuels conservés", "Audit gratuit en visio"],
    "blocks": [
        {"type": "pains", "eyebrow": "Le quotidien", "title": "Les tâches qui prennent le plus de temps",
         "items": [
             ("Les devis et factures ressaisis", "Un devis préparé dans un outil, recopié dans le CRM, puis refait pour la facture."),
             ("Les relances oubliées", "Impayés, devis sans réponse, prospects à rappeler : tout dépend de la mémoire de quelqu'un."),
             ("Le reporting du lundi", "Des chiffres rassemblés à la main dans plusieurs fichiers, déjà dépassés à l'envoi."),
             ("Des logiciels qui ne se parlent pas", "Chaque outil fait bien son travail, mais l'information circule mal entre eux."),
         ]},
        {"type": "cards", "tint": True, "eyebrow": "Ce qu'on automatise", "title": "Les automatisations les plus demandées à Toulouse",
         "cols": 3,
         "items": [
             {"title": "Devis et factures", "text": "Pré-remplis depuis le CRM, envoyés et archivés sans ressaisie.", "href": "/blog/automatiser-devis-factures/", "more": "Lire le guide"},
             {"title": "Relances clients", "text": "Un scénario régulier qui s'arrête dès que le client répond ou paie.", "href": "/blog/automatiser-relances-clients/", "more": "Lire le guide"},
             {"title": "Reporting", "text": "Un tableau de bord alimenté automatiquement, livré chaque semaine.", "href": "/blog/automatiser-reporting/", "more": "Lire le guide"},
             {"title": "CRM à jour", "text": "Chaque email, chaque devis remonte seul dans la bonne fiche.", "href": "/blog/automatisation-crm/", "more": "Lire le guide"},
             {"title": "Agents IA", "text": "Un assistant qui répond aux demandes, qualifie et prépare les réponses, sous votre contrôle.", "href": "/agents-ia/", "more": "Découvrir les agents IA"},
             {"title": "Outils d'automatisation", "text": "Make, n8n ou Zapier : comment choisir selon votre équipe et vos données.", "href": "/blog/make-vs-n8n-vs-zapier/", "more": "Comparer les outils"},
         ]},
        {"type": "split", "eyebrow": "Le contexte toulousain", "title": "Une ville où les PME travaillent beaucoup avec des documents et des commandes",
         "md": "Toulouse concentre une forte activité aéronautique et spatiale, avec un tissu dense de sous-traitants, de bureaux d'études et de PME de services. "
               "Ces entreprises manipulent beaucoup de devis, de cahiers des charges, de commandes et de relances. C'est là que l'automatisation rend le plus de temps.\n\n"
               "Le travail se fait à distance, en visio, pour l'audit comme pour la mise en place. Une agence d'automatisation, ou un consultant en automatisation qui connaît l'IA pour PME, peut vous accompagner de l'audit au suivi.",
         "bullets": ["Devis et suivi de commandes chez les sous-traitants", "Classement des documents techniques", "Relances et facturation dans les services", "Reporting d'activité sans ressaisie"]},
        {"type": "split", "tint": True, "reverse": True, "eyebrow": "Choisir ses outils", "title": "Quelle plateforme pour relier vos logiciels ?",
         "md": "Pour la plupart des PME, deux plateformes couvrent le besoin : **Make** pour une équipe qui veut suivre et modifier ses scénarios, "
               "**n8n** pour les flux complexes ou les données sensibles, qu'on peut héberger soi-même. Le détail est dans notre [comparatif Make, n8n et Zapier](/blog/make-vs-n8n-vs-zapier/).\n\n"
               "Le bon choix dépend de vos logiciels actuels : on commence par les vérifier pendant l'audit.",
         "bullets": ["Pas de migration de vos données", "Vous restez propriétaire des automatisations", "Alertes en cas d'échec d'un scénario"]},
        {"type": "split", "eyebrow": "Agent IA", "title": "Un agent IA à Toulouse pour les demandes répétitives",
         "md": "Un agent IA peut répondre aux demandes courantes, qualifier une demande et préparer une réponse. Il transmet à une personne ce qui sort du cadre.",
         "bullets": ["Réponse aux questions fréquentes", "Qualification de la demande", "Passage de relais à un collaborateur"]},
        {"type": "steps"},
        {"type": "links", "tint": True, "eyebrow": "Pour aller plus loin", "title": "Nos pages sur l'automatisation",
         "slugs": ["automatisation-pme", "ia-pour-pme", "agents-ia", "automatisation-make-n8n", "recrutement", "concessions-automobiles", "industrie"]},
        {"type": "articles", "segment": "pme", "max": 3, "title": "Guides pratiques pour les PME"},
        {"type": "faq", "title": "Questions fréquentes sur l'automatisation à Toulouse"},
    ],
    "faq": [
        ("Combien coûte une automatisation pour une PME à Toulouse ?",
         "Le prix dépend du nombre d'outils à relier et de la complexité des règles. L'audit est gratuit ; le devis est établi chantier par chantier, avec le gain de temps estimé pour chaque ligne. Voir [le prix d'une automatisation](/blog/prix-automatisation/)."),
        ("Faut-il être à Toulouse pour travailler avec vous ?",
         "Non. L'audit et le suivi se font en visio. Un rendez-vous sur place à Toulouse peut être étudié selon le projet."),
        ("Par quelle tâche commencer ?",
         "Par celle qui revient chaque semaine et qui déplace de l'information d'un outil à un autre : souvent les devis, les factures ou les relances. Un seul chantier court suffit pour mesurer le gain."),
        ("Quelle différence entre automatisation et IA ?",
         "L'automatisation exécute des règles fixes. L'IA traite ce qui est flou, comme un email mal formulé ou un document scanné. Les deux se combinent très bien."),
        ("Faut-il changer nos logiciels ?",
         "Non. On relie les outils que vous utilisez déjà, et on ne remplace un logiciel que s'il bloque vraiment."),
    ],
}

HUBS.append(TOULOUSE_GUIDE)

# Pages locales (villes + index des zones), définies dans cities.py
from cities import CITY_HUBS  # noqa: E402

HUBS += CITY_HUBS
