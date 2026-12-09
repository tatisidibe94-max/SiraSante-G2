# PRODUCT BACKLOG — SIRASANTÉ G2

**Projet :** SiraSanté — CSCOM Benkadi, Commune VI, Bamako  
**Équipe :** SiraCare — Groupe G2  
**Formation :** Licence 3 Génie Logiciel — ITMA  
**Année universitaire :** 2026–2027  
**Méthode :** Scrum

## 1. Objectif

Le Product Backlog présente les fonctionnalités nécessaires à la réalisation du système d'information SiraSanté.

Il est organisé en sept modules. Les fonctionnalités Must constituent le périmètre prioritaire du prototype. Les fonctionnalités Should et Could seront réalisées selon la progression du projet et la capacité de l'équipe.

Les User Stories sont formulées selon le modèle :

**En tant que [rôle], je veux [action], afin de [bénéfice].**

Chaque User Story comporte des critères d'acceptation vérifiables, une priorité, une estimation et une référence au besoin correspondant.

## 2. Rôles de l'application

| Rôle | Responsabilités |
|---|---|
| Agent de réception | Accueil et enregistrement des patients, recherche des dossiers et visites |
| Agent de suivi | Suivi et prise en charge des patients |
| Agent de pharmacie | Gestion des produits et des mouvements de stock |
| Médecin-chef | Supervision et autorisations |
| Caissier | Gestion des tickets et des paiements |
| Responsable des rapports | Production des rapports d'activité |

Le patient est un acteur externe du système. Il ne fait pas partie des rôles de connexion du personnel.

## 3. Priorités

- **Must :** indispensable au périmètre minimal du prototype.
- **Should :** important, mais non indispensable au noyau initial.
- **Could :** souhaitable si la capacité de l'équipe le permet.
- **Won't :** fonctionnalité explicitement écartée pour la période considérée.

Les Story Points sont des estimations initiales à réévaluer collectivement par l'équipe. Les statuts sont initialisés à « À faire ».

---

# 4. Liste des User Stories

## MODULE M1 — Authentification et gestion des rôles

### US01 — Connexion à l'application

**User Story :** En tant qu'agent de réception, je veux me connecter à l'application afin d'accéder à mon espace de travail sécurisé.

**Critères d'acceptation :**
1. Des identifiants valides permettent à un membre du personnel d'accéder à son compte.
2. Des identifiants incorrects entraînent un refus de connexion accompagné d'un message d'erreur.
3. Après connexion, les fonctionnalités accessibles correspondent aux permissions du rôle attribué.

- **Référence :** Q01.
- **Priorité :** Must.
- **Estimation initiale :** 3 points.
- **Sprint proposé :** Sprint 1.
- **Statut :** À faire.

### US02 — Création des comptes du personnel

**User Story :** En tant que médecin-chef, je veux créer les comptes du personnel afin de permettre aux agents autorisés d'utiliser l'application.

**Critères d'acceptation :**
1. La création d'un compte permet de renseigner l'identité du membre du personnel, son identifiant et son rôle.
2. Le système refuse la création d'un compte avec un identifiant déjà utilisé.
3. Un compte créé et activé permet à son titulaire de se connecter.

- **Référence :** Q01.
- **Priorité :** Must.
- **Estimation initiale :** 3 points.
- **Sprint proposé :** Sprint 1.
- **Statut :** À faire.

### US03 — Attribution des rôles et contrôle des accès

**User Story :** En tant que médecin-chef, je veux attribuer un rôle à chaque membre du personnel afin de limiter son accès aux fonctionnalités correspondant à ses responsabilités.

**Critères d'acceptation :**
1. Le médecin-chef peut attribuer à un compte l'un des rôles prévus dans l'application.
2. Les fonctionnalités accessibles dépendent du rôle attribué.
3. Une tentative d'accès à une fonctionnalité non autorisée est refusée.

- **Référence :** Q01 et module M1 du sujet.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 1.
- **Statut :** À faire.

## MODULE M2 — Gestion du dossier patient

### US04 — Création d'un dossier patient

**User Story :** En tant qu'agent de réception, je veux enregistrer un nouveau patient afin de disposer de son dossier médical numérique.

**Critères d'acceptation :**
1. Le formulaire permet de saisir les informations d'identification du patient prévues par le dossier : nom, prénom, âge ou date de naissance, sexe, adresse et téléphone.
2. Le système attribue automatiquement un numéro de dossier unique au patient.
3. Le dossier enregistré peut être consulté par les membres du personnel habilités.

- **Référence :** Q02.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 1.
- **Statut :** À faire.

### US05 — Recherche d'un patient

**User Story :** En tant qu'agent de réception, je veux rechercher un patient afin de retrouver rapidement son dossier sans en créer un nouveau inutilement.

**Critères d'acceptation :**
1. La recherche peut être effectuée à partir du nom, du prénom, du numéro de téléphone ou du numéro de dossier.
2. Le système affiche les dossiers correspondant aux informations saisies.
3. Un message explicite apparaît lorsqu'aucun dossier ne correspond à la recherche.

- **Référence :** Q02, Q03 et module M2 du sujet.
- **Priorité :** Must.
- **Estimation initiale :** 3 points.
- **Sprint proposé :** Sprint 1.
- **Statut :** À faire.

### US06 — Détection des dossiers potentiellement en double

**User Story :** En tant qu'agent de réception, je veux être averti lorsqu'un dossier similaire existe afin d'éviter la création de doublons de patients.

**Critères d'acceptation :**
1. Le système recherche des correspondances à partir des informations d'identification disponibles.
2. Une alerte est affichée lorsqu'un dossier potentiellement similaire est trouvé.
3. L'agent peut consulter le dossier existant avant de poursuivre la création.

- **Référence :** Q02.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 1.
- **Statut :** À faire.

### US07 — Enregistrement d'une visite

**User Story :** En tant qu'agent de réception, je veux enregistrer l'arrivée d'un patient afin de suivre son passage au CSCOM.

**Critères d'acceptation :**
1. Une visite est associée à un dossier patient existant.
2. La date d'arrivée et le service concerné sont enregistrés.
3. La visite apparaît dans l'historique du patient.

- **Référence :** Q03.
- **Priorité :** Must.
- **Estimation initiale :** 3 points.
- **Sprint proposé :** Sprint 1.
- **Statut :** À faire.

## MODULE M3 — Gestion des consultations

### US08 — Enregistrement d'une consultation

**User Story :** En tant qu'agent de suivi, notamment infirmier, je veux enregistrer une consultation afin de conserver les informations relatives à la prise en charge du patient.

**Critères d'acceptation :**
1. La consultation est associée à une visite et à un patient existants.
2. La date, le motif, les observations et le diagnostic sont enregistrés.
3. Les informations de la consultation sont consultables dans le dossier du patient par le personnel habilité.

- **Référence :** Q03 et Q04.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 2.
- **Statut :** À faire.

### US09 — Enregistrement d'une prescription

**User Story :** En tant que professionnel de santé habilité à prescrire, je veux enregistrer une prescription afin de conserver le traitement recommandé au patient.

**Critères d'acceptation :**
1. Une prescription est associée à une consultation existante.
2. Chaque ligne de prescription permet de renseigner le produit, la quantité, la posologie et la durée du traitement.
3. La prescription enregistrée est consultable depuis la consultation concernée.

- **Référence :** Module M3 du cahier des charges.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 2.
- **Statut :** À faire.

### US10 — Gestion des rendez-vous de suivi

**User Story :** En tant qu'agent de suivi, notamment sage-femme, je veux planifier les rendez-vous des patients afin d'assurer le suivi des vaccinations et des grossesses.

**Critères d'acceptation :**
1. Un rendez-vous est associé à un patient, à un type de suivi et à une date prévue.
2. Les rendez-vous enregistrés sont consultables par le personnel habilité.
3. Le système permet d'identifier les rendez-vous prévus, réalisés ou manqués.

- **Référence :** Q12, Q13 et Q14.
- **Priorité :** Must.
- **Estimation initiale :** 8 points.
- **Sprint proposé :** Sprint 2 ou 3 selon la planification de l'équipe.
- **Statut :** À faire.

## MODULE M4 — Gestion de la pharmacie et du stock

### US11 — Enregistrement des entrées en stock

**User Story :** En tant qu'agent de pharmacie, je veux enregistrer les entrées de produits par lot afin de connaître les quantités disponibles et leurs dates de péremption.

**Critères d'acceptation :**
1. Un produit peut être identifié par son code et son nom.
2. Chaque lot enregistré comporte un numéro de lot, une quantité et une date de péremption.
3. L'enregistrement d'une entrée augmente la quantité disponible et conserve une trace du mouvement.

- **Référence :** Module M4 du cahier des charges.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 3.
- **Statut :** À faire.

### US12 — Enregistrement des sorties de stock

**User Story :** En tant qu'agent de pharmacie, je veux enregistrer les sorties de produits afin de maintenir un état fiable du stock disponible.

**Critères d'acceptation :**
1. Le système permet de sélectionner le produit et le lot concernés par la sortie.
2. Le système refuse une sortie supérieure à la quantité disponible ou provenant d'un lot périmé.
3. Chaque sortie diminue la quantité disponible et crée un mouvement daté.

- **Référence :** Module M4 du cahier des charges.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 3.
- **Statut :** À faire.

## MODULE M5 — Gestion de la caisse

### US13 — Émission d'un ticket

**User Story :** En tant que caissier, je veux établir un ticket correspondant à une prestation afin de déterminer le montant dû par le patient.

**Critères d'acceptation :**
1. Chaque ticket est associé à une visite et possède un numéro unique.
2. Le montant du ticket correspond au tarif applicable à la prestation.
3. Le ticket affiche la prestation, le montant et son état de paiement.

- **Référence :** Q03 et module M5 du sujet.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 2.
- **Statut :** À faire.

### US14 — Enregistrement d'un paiement

**User Story :** En tant que caissier, je veux enregistrer le paiement d'un ticket afin de conserver une trace des recettes encaissées.

**Critères d'acceptation :**
1. Le système permet d'enregistrer un paiement en espèces et de l'associer au ticket concerné.
2. Le montant, la date, le mode de paiement et le caissier responsable sont conservés.
3. Après paiement intégral, le ticket passe à l'état « payé ».

- **Référence :** Q05 et Q06.
- **Priorité :** Must.
- **Estimation initiale :** 8 points.
- **Sprint proposé :** Sprint 2.
- **Statut :** À faire.

### US15 — Autorisation d'une prise en charge urgente sans paiement préalable

**User Story :** En tant que médecin-chef, je veux autoriser une prise en charge urgente sans paiement préalable afin de permettre au patient de recevoir les soins nécessaires.

**Critères d'acceptation :**
1. Une prise en charge urgente sans paiement préalable peut être enregistrée.
2. Le système conserve le motif, la date et l'identité de la personne ayant autorisé la prise en charge ainsi que la référence de l'engagement signé.
3. Le montant restant dû est identifiable jusqu'à sa régularisation.

- **Référence :** Q04.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 2.
- **Statut :** À faire.

### US16 — Annulation contrôlée d'un ticket

**User Story :** En tant que caissier, je veux soumettre une demande d'annulation de ticket avec un motif afin que les erreurs de caisse soient traitées de manière contrôlée.

**Critères d'acceptation :**
1. Une demande d'annulation comporte le ticket concerné et un motif obligatoire.
2. Le caissier ne peut pas valider seul une annulation lorsqu'une autorisation est requise.
3. Le ticket initial et la décision d'annulation restent consultables dans l'historique.

- **Référence :** Q07 et Q08.
- **Priorité :** Must.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 2.
- **Statut :** À faire.

### US17 — Clôture journalière de la caisse

**User Story :** En tant que caissier, je veux clôturer ma session de caisse afin de comparer les recettes enregistrées aux montants réellement disponibles.

**Critères d'acceptation :**
1. Le système calcule les recettes enregistrées pendant la session.
2. Le caissier saisit le montant réellement compté et le système signale tout écart.
3. La clôture conserve les résultats et les opérations de la session ; une session clôturée ne reçoit plus de nouveaux paiements.

- **Référence :** Q09.
- **Priorité :** Must.
- **Estimation initiale :** 8 points.
- **Sprint proposé :** Sprint 2.
- **Statut :** À faire.

## MODULE M6 — Rapports et tableau de bord

### US18 — Consultation du tableau de bord

**User Story :** En tant que médecin-chef, je veux consulter les indicateurs d'activité du CSCOM afin de suivre le fonctionnement du centre.

**Critères d'acceptation :**
1. Le tableau de bord affiche le nombre de patients pris en charge sur une période donnée.
2. Il affiche le nombre de cas d'urgence enregistrés sur cette période.
3. Les indicateurs sont calculés à partir des données enregistrées dans le système.

- **Référence :** Q10.
- **Priorité :** Should.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 4.
- **Statut :** À faire.

### US19 — Génération du rapport mensuel

**User Story :** En tant que responsable des rapports, je veux générer un rapport mensuel d'activité afin de faciliter la transmission des informations du CSCOM au District.

**Critères d'acceptation :**
1. Le responsable sélectionne le mois et l'année du rapport.
2. Le rapport généré contient uniquement les données de la période sélectionnée.
3. Les indicateurs sont calculés à partir des données enregistrées.

- **Référence :** Q01, Q11 et contexte pédagogique du rapport du District.
- **Priorité :** Should.
- **Estimation initiale :** 5 points.
- **Sprint proposé :** Sprint 4.
- **Statut :** À faire.

## MODULE M7 — Rappels de rendez-vous

### US20 — Rappels de rendez-vous

**User Story :** En tant qu'agent de suivi, notamment sage-femme, je veux préparer des rappels de rendez-vous pour les patients afin de réduire les rendez-vous manqués.

**Critères d'acceptation :**
1. Le système identifie les rendez-vous concernés par un rappel à partir du délai retenu.
2. Le rappel utilise le numéro de téléphone enregistré dans le dossier du patient.
3. Le système conserve la date de tentative et le statut du rappel.

- **Référence :** Q12, Q13, Q14 et module M7 du sujet.
- **Priorité :** Could.
- **Estimation initiale :** 8 points.
- **Sprint proposé :** Sprint 4.
- **Statut :** À faire.

---

## 5. Exigences transversales

Ces exigences concernent plusieurs modules du système.

- **Sécurité :** authentification des membres du personnel et contrôle des accès selon les rôles.
- **Confidentialité :** accès aux données personnelles et médicales limité aux personnes habilitées.
- **Traçabilité :** conservation de l'historique des opérations sensibles, notamment financières et administratives.
- **Compatibilité :** interface adaptée aux équipements modestes décrits dans le sujet.
- **Fonctionnement sans Internet :** le système doit prendre en compte la contrainte de connexion instable du CSCOM.
- **Intégrité des données :** les conflits de synchronisation ne doivent pas entraîner l'écrasement silencieux de données médicales ou financières.

## 6. Synthèse du backlog

| Module | User Stories | Nombre |
|---|---|---:|
| M1 — Authentification et rôles | US01 à US03 | 3 |
| M2 — Dossier patient | US04 à US07 | 4 |
| M3 — Consultations | US08 à US10 | 3 |
| M4 — Pharmacie et stock | US11 à US12 | 2 |
| M5 — Caisse | US13 à US17 | 5 |
| M6 — Rapports et tableau de bord | US18 à US19 | 2 |
| M7 — Rappels | US20 | 1 |
| **Total** | **US01 à US20** | **20** |

## 7. Répartition prévisionnelle des sprints

La répartition définitive doit être décidée par l'équipe pendant la planification, en tenant compte des dépendances et de la capacité réelle.

| Sprint | Orientation pédagogique |
|---|---|
| Sprint 1 | Connexion et dossier patient |
| Sprint 2 | Consultations, caisse et fonctionnalités mobiles |
| Sprint 3 | Pharmacie, synchronisation et tests |
| Sprint 4 | Rapports, déploiement et stabilisation |

## 8. Critères INVEST

Chaque User Story doit respecter les critères suivants :

- **Independent :** indépendante autant que possible.
- **Negotiable :** négociable avec le client.
- **Valuable :** apporte une valeur au CSCOM ou au patient.
- **Estimable :** peut être estimée par l'équipe.
- **Small :** suffisamment petite pour être réalisée dans un sprint.
- **Testable :** possède des critères d'acceptation vérifiables.

## 9. Questions de suivi

Les points qui nécessitent une décision métier doivent être transmis au client par le Product Owner, notamment :

1. Qui possède le droit de créer les comptes et d'attribuer les rôles ?
2. Le médecin-chef est-il également responsable de l'administration fonctionnelle ?
3. Qui est habilité à autoriser l'annulation d'un ticket ?
4. Quelles opérations doivent être possibles sans connexion Internet ?
5. Quels sont les formats et indicateurs exacts du rapport mensuel du District ?
6. Quel service et quel mécanisme seront utilisés pour les rappels SMS ?
7. Le paiement par Orange Money doit-il être intégré au prototype ou seulement étudié comme évolution ?

## 10. Conclusion

Ce Product Backlog constitue une base de travail pour la conception et le développement de SiraSanté.

Les sept modules sont représentés dans les vingt User Stories. Les modules M1 à M5 constituent le périmètre Must du sujet pédagogique. Les modules M6 et M7 correspondent respectivement aux priorités Should et Could.

Les rôles, les règles métier, les estimations et les choix de réalisation devront rester cohérents avec les décisions prises avec le client et avec les résultats des revues de sprint.