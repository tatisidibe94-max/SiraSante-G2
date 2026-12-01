# PRODUCT BACKLOG — SIRASANTÉ-G2

## 1. Informations générales

- **Projet :** SiraSanté
- **Équipe :** SiraCare
- **Groupe :** G2
- **Établissement concerné :** CSCOM Benkadi, Commune VI, Bamako
- **Client :** Dr Fatoumata Coulibaly
- **Formation :** Licence 3 Génie Logiciel
- **Établissement de formation :** ITMA Bamako
- **Module :** Projet Tutoré 3
- **Méthode de travail :** Scrum allégé
- **Nombre de User Stories :** 20

## 2. Objectif du Product Backlog

Le Product Backlog présente les fonctionnalités nécessaires à la réalisation du système d'information SiraSanté.

Les User Stories sont élaborées à partir du rapport d'entretien client, du cahier des charges et des règles de gestion du projet.

Chaque User Story comporte un acteur, un besoin, un objectif, des critères d'acceptation, une priorité, une estimation et une référence au besoin identifié.

## 3. Définition des priorités — MoSCoW

- **Must :** fonctionnalité indispensable au prototype.
- **Should :** fonctionnalité importante.
- **Could :** fonctionnalité souhaitable mais non prioritaire.
- **Won't :** fonctionnalité non retenue pour la période actuelle de développement.

## 4. Échelle d'estimation

Les estimations sont exprimées en Story Points selon la suite suivante : 1, 2, 3, 5, 8 et 13.

Les estimations et les priorités sont prévisionnelles et devront être validées par l'équipe.

---

## 5. Liste des User Stories

## MODULE M1 — Authentification et gestion des rôles

### US01 — Connexion à l'application

**User Story :**

En tant qu'agent de réception, je veux me connecter à l'application afin d'accéder à mon espace de travail sécurisé.

**Critères d'acceptation :**

1. Des identifiants valides permettent d'accéder à l'application.
2. Des identifiants incorrects entraînent un refus de connexion accompagné d'un message d'erreur.
3. Après connexion, les fonctionnalités accessibles correspondent au rôle du compte.

- **Référence :** Q01
- **Priorité :** Must
- **Estimation :** 3 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US02 — Création des comptes du personnel

**User Story :**

En tant qu'administrateur, je veux créer les comptes du personnel afin de permettre aux employés d'accéder à l'application.

**Critères d'acceptation :**

1. Un compte contient un nom, un identifiant, un mot de passe initial et un rôle.
2. Le système refuse un identifiant déjà utilisé.
3. Un compte créé peut être utilisé pour se connecter.

- **Référence :** Q01
- **Priorité :** Must
- **Estimation :** 3 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US03 — Attribution des rôles

**User Story :**

En tant qu'administrateur, je veux attribuer un rôle à chaque membre du personnel afin de contrôler son accès aux fonctionnalités.

**Critères d'acceptation :**

1. L'administrateur peut sélectionner un rôle pour un compte.
2. Les droits d'accès correspondent au rôle attribué.
3. Toute tentative d'accès à une fonctionnalité non autorisée est refusée.

- **Référence :** Q01
- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 1
- **Statut :** À faire

---

## MODULE M2 — Gestion du dossier patient

### US04 — Création du dossier patient

**User Story :**

En tant qu'agent de réception, je veux enregistrer un nouveau patient afin de disposer de son dossier médical numérique.

**Critères d'acceptation :**

1. Le formulaire permet de renseigner le nom, le prénom, l'âge ou la date de naissance, le sexe, l'adresse, le téléphone et un numéro de contact.
2. Le système attribue automatiquement un numéro de dossier unique au format BKD-AAAA-NNNNN.
3. Le dossier enregistré est consultable par le personnel autorisé.

- **Référence :** Q02 et RG01
- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US05 — Recherche d'un patient

**User Story :**

En tant qu'agent de réception, je veux rechercher un patient afin de retrouver rapidement son dossier.

**Critères d'acceptation :**

1. La recherche peut être effectuée par nom, prénom, téléphone ou numéro de dossier.
2. Le système affiche les dossiers correspondant aux informations saisies.
3. Un message est affiché lorsqu'aucun dossier ne correspond à la recherche.

- **Référence :** Q02, Q03 et cahier des charges M2
- **Priorité :** Must
- **Estimation :** 3 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US06 — Détection des doublons

**User Story :**

En tant qu'agent de réception, je veux être averti lorsqu'un dossier similaire existe afin d'éviter les doublons de patients.

**Critères d'acceptation :**

1. Le système compare le nom, la date de naissance et le numéro de téléphone avec les dossiers existants.
2. Une alerte apparaît lorsqu'un doublon potentiel est détecté.
3. L'agent peut consulter le dossier existant avant de confirmer la création.

- **Référence :** Q02 et RG02
- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 1
- **Statut :** À faire

### US07 — Enregistrement d'une visite

**User Story :**

En tant qu'agent de réception, je veux enregistrer l'arrivée d'un patient afin de suivre son parcours au CSCOM.

**Critères d'acceptation :**

1. Chaque visite est associée à un patient existant.
2. La date d'arrivée, le service concerné et la situation de prise en charge sont enregistrés.
3. La visite apparaît dans l'historique du patient.

- **Référence :** Q03
- **Priorité :** Must
- **Estimation :** 3 points
- **Sprint :** Sprint 1
- **Statut :** À faire

---

## MODULE M3 — Gestion des consultations

### US08 — Enregistrement d'une consultation

**User Story :**

En tant qu'infirmier, je veux enregistrer une consultation afin de conserver les informations relatives à la prise en charge du patient.

**Critères d'acceptation :**

1. La consultation est associée à une visite du patient.
2. Le système vérifie que les conditions de prise en charge prévues par la RG03 sont respectées.
3. La date, le motif, les observations et le diagnostic de la consultation sont enregistrés.

- **Référence :** Q03, Q04 et RG03
- **Priorité :** Should
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

### US09 — Enregistrement d'une prescription

**User Story :**

En tant que prescripteur habilité, je veux enregistrer les médicaments prescrits afin de conserver le traitement recommandé au patient.

**Critères d'acceptation :**

1. Chaque ligne de prescription est associée à une consultation et à un produit.
2. La quantité, la posologie et la durée du traitement peuvent être renseignées.
3. Les prescriptions enregistrées sont consultables depuis la consultation concernée.

- **Référence :** Cahier des charges M3
- **Priorité :** Should
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

### US10 — Gestion des rendez-vous

**User Story :**

En tant que sage-femme, je veux planifier les rendez-vous des patients afin d'assurer le suivi des vaccinations et des grossesses.

**Critères d'acceptation :**

1. Chaque rendez-vous contient un patient, un type de suivi et une date prévue.
2. Les prochaines dates peuvent être calculées selon des intervalles configurables.
3. Le système distingue la date prévue de la date réelle et permet d'identifier les rendez-vous honorés ou manqués.

- **Référence :** Q12, Q13 et Q14
- **Priorité :** Should
- **Estimation :** 8 points
- **Sprint :** À planifier
- **Statut :** À faire

---

## MODULE M4 — Gestion de la pharmacie et du stock

### US11 — Enregistrement des entrées en stock

**User Story :**

En tant qu'agent de pharmacie, je veux enregistrer les entrées de médicaments par lot afin de connaître les quantités disponibles et leurs dates de péremption.

**Critères d'acceptation :**

1. Chaque produit est identifié par un code, un nom et une forme pharmaceutique.
2. Chaque lot est associé à un produit et possède un numéro de lot, une quantité et une date de péremption.
3. Une entrée augmente la quantité disponible et crée un mouvement de stock daté.

- **Référence :** Cahier des charges M4 et RG06
- **Priorité :** Should
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

### US12 — Enregistrement des sorties de stock

**User Story :**

En tant qu'agent de pharmacie, je veux enregistrer les sorties de médicaments afin de maintenir un stock fiable.

**Critères d'acceptation :**

1. Le système propose en priorité le lot non périmé dont la date de péremption est la plus proche, selon la méthode FEFO.
2. Le système refuse une sortie supérieure à la quantité disponible ou provenant d'un lot périmé.
3. Chaque sortie diminue le stock et crée un mouvement indiquant la date, la quantité et l'agent responsable.

- **Référence :** Cahier des charges M4 et RG06
- **Priorité :** Should
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

---

## MODULE M5 — Gestion de la caisse

### US13 — Émission d'un ticket

**User Story :**

En tant que caissier, je veux établir un ticket correspondant à une prestation afin de déterminer le montant à payer par le patient.

**Critères d'acceptation :**

1. Chaque ticket est associé à une visite et possède un numéro unique.
2. Le système applique les tarifs suivants : adulte 1 000 FCFA, enfant de moins de 5 ans et CPN 500 FCFA, vaccination gratuite.
3. Le ticket affiche la prestation, le montant et son état de paiement.

- **Référence :** Q03 et RG04
- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 2
- **Statut :** À faire

### US14 — Encaissement d'un ticket

**User Story :**

En tant que caissier, je veux encaisser un ticket afin d'enregistrer le paiement d'une prestation.

**Critères d'acceptation :**

1. Le paiement peut être enregistré en espèces ou par Mobile Money, notamment Orange Money, dans une session de caisse ouverte.
2. Pour un paiement Mobile Money, la référence de transaction est obligatoire et unique. Une référence déjà utilisée entraîne un refus accompagné d'un message d'erreur.
3. Après validation du paiement intégral, le ticket devient payé et la transaction est conservée avec son montant, sa date, son mode et le caissier responsable.

- **Référence :** Q05, Q06, RG08 et cahier des charges M5
- **Priorité :** Must
- **Estimation :** 8 points
- **Sprint :** Sprint 2
- **Statut :** À faire

### US15 — Autorisation d'une urgence sans paiement préalable

**User Story :**

En tant que médecin-chef, je veux autoriser une prise en charge urgente sans paiement préalable afin de permettre au patient de recevoir les soins nécessaires.

**Critères d'acceptation :**

1. Une autorisation exceptionnelle peut être enregistrée pour une visite urgente.
2. Le système conserve le motif, la date, le médecin-chef responsable et la référence de l'engagement signé.
3. Le paiement différé reste identifiable jusqu'à sa régularisation.

- **Référence :** Q04 et RG03
- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 2
- **Statut :** À faire

### US16 — Annulation contrôlée d'un ticket

**User Story :**

En tant que médecin-chef, je veux contrôler les annulations de tickets afin d'éviter les opérations financières injustifiées.

**Critères d'acceptation :**

1. Le caissier ne peut pas annuler un ticket sans autorisation.
2. Le motif de l'annulation est obligatoire.
3. Le ticket annulé reste dans l'historique avec la date, le motif et l'identité du responsable de l'annulation.

- **Référence :** Q07 et Q08
- **Priorité :** Must
- **Estimation :** 5 points
- **Sprint :** Sprint 2
- **Statut :** À faire

### US17 — Clôture journalière de la caisse

**User Story :**

En tant que caissier, je veux clôturer ma session de caisse afin de vérifier les recettes enregistrées pendant la journée.

**Critères d'acceptation :**

1. Le système calcule les recettes de la session ouverte en distinguant les espèces des paiements Mobile Money.
2. Le caissier saisit le montant réellement disponible en espèces et justifie tout écart constaté avec le montant attendu.
3. Une session clôturée ne peut plus être modifiée ni recevoir de nouveaux paiements.

- **Référence :** Q09 et RG09
- **Priorité :** Must
- **Estimation :** 8 points
- **Sprint :** Sprint 2
- **Statut :** À faire

---

## MODULE M6 — Rapports et tableau de bord

### US18 — Consultation du tableau de bord

**User Story :**

En tant que médecin-chef, je veux consulter les indicateurs du CSCOM afin de suivre les activités du centre.

**Critères d'acceptation :**

1. Le tableau de bord affiche le nombre de patients pris en charge.
2. Le tableau de bord affiche le nombre de cas d'urgence enregistrés.
3. Les informations de connexion du personnel sont consultables par le médecin-chef.

- **Référence :** Q10
- **Priorité :** Should
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

### US19 — Génération d'un rapport mensuel

**User Story :**

En tant que médecin-chef, je veux générer un rapport mensuel afin de faciliter la transmission des informations au ministère de la Santé.

**Critères d'acceptation :**

1. Le médecin-chef peut sélectionner le mois et l'année du rapport.
2. Le système génère un rapport contenant uniquement les données de la période sélectionnée.
3. Les indicateurs d'activité retenus sont calculés à partir des données enregistrées dans le système.

- **Référence :** Q11
- **Priorité :** Should
- **Estimation :** 5 points
- **Sprint :** À planifier
- **Statut :** À faire

---

## MODULE M7 — Rappels SMS

### US20 — Envoi des rappels de rendez-vous

**User Story :**

En tant que sage-femme, je veux que les patients reçoivent un rappel SMS avant leur rendez-vous afin de réduire les absences.

**Critères d'acceptation :**

1. Le système identifie les rendez-vous à venir selon un délai de rappel configurable.
2. Un rappel est envoyé au numéro de téléphone enregistré pour le patient.
3. Le système conserve la date d'envoi et le statut du rappel : en attente, envoyé ou échoué.

- **Référence :** Q12, Q13, Q14 et cahier des charges M7
- **Priorité :** Could
- **Estimation :** 8 points
- **Sprint :** À planifier
- **Statut :** À faire

---

## 6. Synthèse du Product Backlog

| Module | User Stories | Nombre | Points |
|---|---|---:|---:|
| M1 — Authentification et rôles | US01 à US03 | 3 | 11 |
| M2 — Dossier patient | US04 à US07 | 4 | 16 |
| M3 — Consultations | US08 à US10 | 3 | 18 |
| M4 — Pharmacie et stock | US11 à US12 | 2 | 10 |
| M5 — Caisse | US13 à US17 | 5 | 31 |
| M6 — Rapports et tableau de bord | US18 à US19 | 2 | 10 |
| M7 — Rappels SMS | US20 | 1 | 8 |
| **Total** | **US01 à US20** | **20** | **104** |

## 7. Répartition prévisionnelle des sprints

### Sprint 1 — Authentification et dossier patient

**Objectif :** Permettre au personnel de se connecter à l'application et de gérer les dossiers patients.

- US01 — Connexion à l'application.
- US02 — Création des comptes du personnel.
- US03 — Attribution des rôles.
- US04 — Création du dossier patient.
- US05 — Recherche d'un patient.
- US06 — Détection des doublons.
- US07 — Enregistrement d'une visite.

**Total :** 7 User Stories, 27 points.

### Sprint 2 — Gestion de la caisse

**Objectif :** Permettre la gestion des tickets, des paiements et des sessions de caisse.

- US13 — Émission d'un ticket.
- US14 — Encaissement d'un ticket.
- US15 — Autorisation d'une urgence sans paiement préalable.
- US16 — Annulation contrôlée d'un ticket.
- US17 — Clôture journalière de la caisse.

**Total :** 5 User Stories, 31 points.

### Fonctionnalités à planifier

Les User Stories des modules M3, M4, M6 et M7 seront prises en compte dans la conception générale du système.

Leur réalisation dépendra du temps disponible et de la capacité de l'équipe.

**Total :** 8 User Stories, 46 points.

## 8. Exigences transversales

Les exigences suivantes s'appliquent aux différents modules du système :

- Protection des données personnelles et médicales.
- Contrôle des accès selon les rôles.
- Traçabilité des opérations sensibles.
- Compatibilité avec les équipements du CSCOM.
- Fonctionnement hors-ligne pour les fonctionnalités essentielles.
- Stockage local des données en attente de synchronisation.
- Utilisation d'identifiants techniques UUID pour les enregistrements hors-ligne.
- Synchronisation lors du rétablissement de la connexion.
- Gestion des conflits selon la dernière modification horodatée, avec journalisation des conflits conformément à la RG12.

**Références :** Q15, Q16 et RG12.

## 9. Vérification selon les critères INVEST

Les User Stories devront être vérifiées selon les critères suivants :

- **I — Independent :** limiter les dépendances entre les User Stories.
- **N — Negotiable :** permettre la discussion avec le client.
- **V — Valuable :** apporter une valeur au personnel ou aux patients.
- **E — Estimable :** permettre une estimation de l'effort.
- **S — Small :** conserver un périmètre réalisable dans un sprint.
- **T — Testable :** disposer de critères d'acceptation vérifiables.

## 10. Points à valider

- Les modalités précises de gestion de la pharmacie.
- Les informations obligatoires des rapports mensuels.
- Le délai et le contenu des rappels SMS.
- Les droits d'autorisation des annulations.
- Les modalités d'ouverture des sessions de caisse.
- Les modalités de correction des tickets déjà payés.
- La conformité de l'ensemble des fonctionnalités aux règles RG01 à RG12.
- Les estimations et la capacité de réalisation de l'équipe.

## 11. Conclusion

Ce Product Backlog constitue la base de la conception et du développement de SiraSanté.

Les sept modules sont représentés dans les 20 User Stories. Les modules M1, M2 et M5 sont prioritaires pour la réalisation du prototype.

Le Product Backlog sera mis à jour en fonction des retours du client, des observations du professeur et des résultats des revues de sprint.
