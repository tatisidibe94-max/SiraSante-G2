# PRODUCT BACKLOG — SIRASANTÉ

## 1. Informations générales

- **Nom du projet :** SiraSanté
- **Équipe :** SiraCare
- **Établissement :** CSCOM Benkadi, Commune VI, Bamako
- **Client :** Dr Fatoumata Coulibaly
- **Formation :** Licence 3 Génie Logiciel
- **Établissement de formation :** ITMA Bamako
- **Module :** Projet Tutoré 3
- **Méthode de travail :** Scrum allégé
- **Nombre total de User Stories :** 20

## 2. Objectif du Product Backlog

Le Product Backlog présente les fonctionnalités que notre équipe souhaite développer pour répondre aux besoins du CSCOM Benkadi.

Les User Stories sont construites à partir des réponses recueillies pendant l'entretien avec le médecin-chef et des besoins identifiés dans le rapport d'entretien.

Chaque User Story décrit un besoin du point de vue de l'utilisateur, les critères permettant de vérifier son fonctionnement, sa priorité et son estimation.

## 3. Définition des priorités

- **Must :** fonctionnalité indispensable au fonctionnement du système.
- **Should :** fonctionnalité importante à réaliser après les fonctionnalités prioritaires.
- **Could :** fonctionnalité utile, mais non indispensable dans l'immédiat.
- **Won't :** fonctionnalité qui ne sera pas réalisée dans les deux mini-sprints actuels.

Les priorités proposées par l'équipe devront être discutées et validées avec le client.

## 4. Échelle d'estimation

L'équipe utilise les points suivants pour estimer l'effort de réalisation :

- 1 point : très faible effort.
- 2 points : faible effort.
- 3 points : effort moyen.
- 5 points : effort important.
- 8 points : effort élevé.
- 13 points : effort très élevé.

Une User Story estimée à plus de 13 points devra être divisée en plusieurs User Stories plus petites.

---

# 5. LISTE DES USER STORIES

## MODULE M1 — Authentification et gestion des rôles

### US01 — Connexion des utilisateurs

**User Story :**

En tant qu'utilisateur du CSCOM, je veux me connecter à l'application avec mon identifiant et mon mot de passe afin d'accéder aux fonctionnalités autorisées.

**Critères d'acceptation :**
1. Le système accepte les identifiants corrects et ouvre une session.
2. Le système refuse les identifiants incorrects.
3. L'utilisateur doit être authentifié avant d'accéder aux fonctionnalités protégées.

- **Priorité :** Must
- **Estimation :** 3 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US02 — Gestion des rôles des utilisateurs

**User Story :**

En tant qu'administrateur, je veux attribuer un rôle à chaque utilisateur afin de limiter son accès aux fonctionnalités selon ses responsabilités au CSCOM.

**Critères d'acceptation :**
1. L'administrateur peut attribuer un rôle à chaque utilisateur.
2. Le système distingue les profils de réception, de prestataires de soins, de médecin-chef et de caisse.
3. Un utilisateur ne peut accéder qu'aux fonctionnalités autorisées pour son rôle.

- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US03 — Création des comptes du personnel

**User Story :**

En tant qu'administrateur, je veux créer les comptes des membres du personnel afin de leur permettre d'utiliser l'application selon leurs responsabilités.

**Critères d'acceptation :**
1. L'administrateur peut enregistrer un nouvel utilisateur.
2. Chaque compte possède un identifiant et un rôle.
3. Le système empêche la création de plusieurs comptes avec le même identifiant.

- **Priorité :** Must
- **Estimation :** 3 points
- **Sprint :** Sprint 1
- **Statut :** À faire

---

## MODULE M2 — Gestion du dossier patient

### US04 — Enregistrement d'un nouveau patient

**User Story :**

En tant qu'agent de réception, je veux enregistrer les informations personnelles d'un nouveau patient afin de créer son dossier et faciliter sa prise en charge.

**Critères d'acceptation :**
1. Le formulaire contient le nom, le prénom, l'âge ou la date de naissance, le sexe, l'adresse et le numéro de téléphone.
2. Le système permet d'enregistrer au moins un numéro de contact.
3. Le système attribue un identifiant unique au patient selon la règle RG01.

- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US05 — Attribution d'un identifiant unique au patient

**User Story :**

En tant qu'agent de réception, je veux que le système attribue automatiquement un identifiant à chaque nouveau patient afin de faciliter son identification et la recherche de son dossier.

**Critères d'acceptation :**
1. Chaque nouveau patient reçoit un identifiant unique.
2. L'identifiant respecte le format BKD-AAAA-NNNNN défini par la règle RG01.
3. Deux patients ne peuvent pas posséder le même identifiant.

- **Priorité :** Must
- **Estimation :** 3 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US06 — Recherche d'un patient

**User Story :**

En tant qu'agent de réception, je veux rechercher un patient à partir de son nom, de son téléphone ou de son numéro de dossier afin de retrouver rapidement ses informations.

**Critères d'acceptation :**
1. Le système permet une recherche par nom, téléphone ou identifiant du patient.
2. Les résultats correspondent aux informations saisies.
3. L'agent autorisé peut consulter le dossier du patient sélectionné.

- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US07 — Détection des doublons de patients

**User Story :**

En tant qu'agent de réception, je veux que le système signale les patients ayant des informations similaires afin d'éviter la création de plusieurs dossiers pour une même personne.

**Critères d'acceptation :**
1. Le système vérifie les informations du patient avant de créer un nouveau dossier.
2. Une alerte apparaît lorsqu'un patient présente des informations similaires à un dossier existant.
3. L'agent peut vérifier le dossier existant avant de poursuivre l'enregistrement, conformément à la règle RG02.

- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 1
- **Statut :** À faire

---

## MODULE M3 — Gestion des consultations

### US08 — Enregistrement d'une consultation

**User Story :**

En tant que prestataire de soins, je veux enregistrer les informations d'une consultation afin de conserver une trace de la prise en charge du patient.

**Critères d'acceptation :**
1. Le prestataire peut sélectionner le dossier du patient concerné.
2. Le système permet d'enregistrer la date et les informations de consultation.
3. La consultation est associée au dossier du patient.

- **Priorité :** Should
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

### US09 — Gestion du calendrier des rendez-vous

**User Story :**

En tant que responsable du CSCOM, je veux disposer d'un calendrier configurable afin d'organiser les rendez-vous de vaccination et le suivi des femmes enceintes.

**Critères d'acceptation :**
1. Le système permet d'enregistrer les rendez-vous des patients.
2. Le calendrier distingue les rendez-vous de vaccination et de suivi de grossesse.
3. Les paramètres du calendrier peuvent être configurés par l'administration.

- **Priorité :** Should
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

### US10 — Suivi des dates de consultation

**User Story :**

En tant que prestataire de soins, je veux enregistrer séparément la date prévue et la date réelle de consultation afin de suivre les rendez-vous et les présentations des patients.

**Critères d'acceptation :**
1. Le système conserve la date de planification du rendez-vous.
2. Le prestataire peut enregistrer la date réelle de présentation du patient.
3. Le système permet d'identifier les rendez-vous respectés et ceux qui ne l'ont pas été.

- **Priorité :** Should
- **Estimation :** 3 points
- **Sprint :** À planifier
- **Statut :** À faire

---

## MODULE M4 — Gestion de la pharmacie et du stock

**Remarque :** Les notes de l'entretien sur les médicaments et les commandes sont incomplètes. Ces fonctionnalités sont donc des propositions à confirmer avec le client.

### US11 — Enregistrement des médicaments

**User Story :**

En tant qu'agent de pharmacie, je veux enregistrer les médicaments disponibles afin de disposer d'une liste organisée des produits gérés par le CSCOM.

**Critères d'acceptation :**
1. L'agent peut enregistrer le nom d'un médicament.
2. Le système permet de renseigner les informations nécessaires sur le produit.
3. Chaque médicament enregistré peut être retrouvé dans la liste des produits.

- **Priorité :** Could
- **Estimation :** 3 points
- **Sprint :** À planifier
- **Statut :** À faire

### US12 — Suivi des quantités en stock

**User Story :**

En tant qu'agent de pharmacie, je veux consulter les quantités disponibles des médicaments afin de mieux suivre l'état du stock.

**Critères d'acceptation :**
1. Le système affiche la quantité disponible de chaque médicament enregistré.
2. L'agent peut consulter les informations relatives au stock.
3. Le système peut signaler une quantité faible selon un seuil défini par l'administration.

- **Priorité :** Could
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

---

## MODULE M5 — Gestion de la caisse

### US13 — Enregistrement des paiements

**User Story :**

En tant que caissier, je veux enregistrer les paiements des patients afin de conserver une trace des recettes du CSCOM.

**Critères d'acceptation :**
1. Le caissier peut sélectionner le patient concerné.
2. Le montant payé et la date du paiement sont enregistrés.
3. Le système conserve les informations de chaque transaction.

- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 2
- **Statut :** À faire

### US14 — Application des tarifs des prestations

**User Story :**

En tant que caissier, je veux que le système applique les tarifs correspondant aux prestations afin de calculer correctement les montants à payer.

**Critères d'acceptation :**
1. Le système applique le tarif adulte de 1 000 FCFA.
2. Le système applique le tarif de 500 FCFA pour les enfants de moins de 5 ans et la CPN.
3. Le système applique la gratuité aux vaccinations, conformément à la règle RG04.

- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 2
- **Statut :** À faire

### US15 — Gestion des urgences sans paiement préalable

**User Story :**

En tant que médecin-chef, je veux autoriser une prise en charge exceptionnelle en cas d'urgence sans paiement préalable afin de permettre au personnel de sauver la vie du patient.

**Critères d'acceptation :**
1. Le système permet d'enregistrer une prise en charge exceptionnelle en cas d'urgence.
2. L'autorisation du médecin-chef et le motif sont enregistrés.
3. Le paiement différé peut être suivi pour permettre sa régularisation, conformément à la règle RG03.

- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 2
- **Statut :** À faire

### US16 — Contrôle des annulations et corrections de tickets

**User Story :**

En tant que responsable de caisse, je veux contrôler les annulations et les corrections de tickets afin d'éviter les pertes financières et les opérations non justifiées.

**Critères d'acceptation :**
1. Le caissier ne peut pas annuler librement un ticket.
2. Toute annulation ou correction nécessite un motif obligatoire.
3. Les opérations autorisées sont conservées dans un historique pour assurer leur traçabilité.

- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 2
- **Statut :** À faire

### US17 — Clôture journalière de la caisse

**User Story :**

En tant que responsable de caisse, je veux effectuer la clôture journalière afin de comparer les recettes attendues avec le montant réellement disponible.

**Critères d'acceptation :**
1. Le système calcule le montant total des paiements enregistrés pendant la journée.
2. Le responsable peut saisir le montant réellement disponible.
3. En cas d'écart, une justification est obligatoire et une caisse clôturée devient non modifiable, conformément à la règle RG09.

- **Priorité :** Must
- **Estimation :** 8 points
- **Sprint :** Sprint 2
- **Statut :** À faire

---

## MODULE M6 — Rapports et tableau de bord

### US18 — Consultation du tableau de bord

**User Story :**

En tant que médecin-chef, je veux consulter un tableau de bord des activités du CSCOM afin de connaître rapidement la situation du centre.

**Critères d'acceptation :**
1. Le tableau de bord affiche le nombre de patients pris en charge.
2. Il permet de visualiser les urgences.
3. Il présente les informations relatives aux temps de connexion des employés.

- **Priorité :** Could
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

### US19 — Génération des rapports mensuels

**User Story :**

En tant que médecin-chef, je veux générer un rapport mensuel des activités du CSCOM afin de faciliter la transmission des informations au ministère.

**Critères d'acceptation :**
1. L'utilisateur autorisé peut sélectionner le mois concerné.
2. Le système génère un rapport pour la période sélectionnée.
3. Le rapport présente les informations d'activité demandées par le ministère, après validation de leur contenu avec le client.

- **Priorité :** Could
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

---

## MODULE M7 — Rappels SMS

### US20 — Préparation des rappels de rendez-vous

**User Story :**

En tant qu'agent de suivi, je veux identifier les patients ayant un rendez-vous de vaccination ou de grossesse afin de préparer les rappels nécessaires et réduire les absences.

**Critères d'acceptation :**
1. Le système permet d'identifier les patients ayant un rendez-vous à venir.
2. L'agent peut consulter la date et les informations du rendez-vous.
3. Le système prévoit la possibilité de préparer un rappel SMS, selon les modalités qui seront validées avec le client.

- **Priorité :** Could
- **Estimation :** 8 points
- **Sprint :** À planifier
- **Statut :** À faire

---

# 6. Synthèse du Product Backlog

| Module | Nombre de User Stories |
|---|---:|
| M1 — Authentification et rôles | 3 |
| M2 — Dossier patient | 4 |
| M3 — Consultations | 3 |
| M4 — Pharmacie et stock | 2 |
| M5 — Caisse | 5 |
| M6 — Rapports et tableau de bord | 2 |
| M7 — Rappels SMS | 1 |
| **TOTAL** | **20** |

# 7. Répartition prévisionnelle des User Stories

## Sprint 1 — Authentification et dossier patient

Les User Stories prévues pour le Sprint 1 sont :

- US01 — Connexion des utilisateurs.
- US02 — Gestion des rôles.
- US03 — Création des comptes.
- US04 — Enregistrement d'un nouveau patient.
- US05 — Attribution d'un identifiant unique.
- US06 — Recherche d'un patient.
- US07 — Détection des doublons.

## Sprint 2 — Gestion de la caisse

Les User Stories prévues pour
