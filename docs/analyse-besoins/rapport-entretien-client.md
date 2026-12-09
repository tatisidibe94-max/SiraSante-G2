# Rapport d'entretien client — SiraSanté-G2

## 1. Informations générales

- **Projet :** SiraSanté
- **Équipe :** SiraCare
- **Groupe :** G2
- **Client :** Dr Fatoumata Coulibaly, médecin-chef du CSCOM Benkadi
- **Établissement :** ITMA Bamako
- **Formation :** Licence 3 Génie Logiciel
- **Année universitaire :** 2026-2027

## 2. Objectif de l'entretien

L'entretien vise à comprendre le fonctionnement actuel du CSCOM Benkadi, à identifier les difficultés rencontrées par le personnel et à recueillir les besoins nécessaires à la conception du système d'information SiraSanté.
## 3. Déroulement de l'entretien et origine des questions

Dans le cadre du Sprint 0, notre groupe G2 a préparé une liste de 10 questions destinées au médecin-chef du CSCOM Benkadi. Lors de l'entretien collectif, le professeur a sélectionné 4 questions dans la liste de chaque groupe afin de structurer les échanges avec le client.

Au total, 16 questions ont ainsi été abordées et leurs réponses ont été recueillies pendant l'entretien.

Le présent rapport rassemble ces 16 questions, reformulées pour faciliter leur compréhension, ainsi que les réponses communiquées par le client et les solutions envisagées par notre équipe.

Le document `questions-client.md` conserve la liste initiale des 10 questions préparées par notre groupe. Il constitue une trace distincte du travail de préparation et ne doit donc pas être confondu avec le compte rendu global de l'entretien.
## 4. Questions et réponses

Les questions suivantes sont reformulées à partir des réponses recueillies pendant l'entretien. Les solutions proposées constituent des orientations pour la conception du système.

### Partie 1 — Gestion des utilisateurs et des patients

#### Q01 — Qui utilisera l'application ?

**Réponse du client :** Les agents d'accueil, les soignants, le médecin-chef et les responsables des rapports.

**Solution envisagée :** Mettre en place un système d'authentification avec des rôles et des droits d'accès adaptés.

#### Q02 — Quelles informations faut-il enregistrer sur un patient ?

**Réponse du client :** Le nom, le prénom, l'âge ou la date de naissance, le sexe, l'adresse, le numéro de téléphone et au moins une personne à contacter.

**Solution envisagée :** Créer une fiche patient contenant les informations nécessaires à son identification.

#### Q03 — Quel est le parcours d'un patient au CSCOM ?

**Réponse du client :** Le patient passe par la réception, présente son assurance ou obtient un ticket, puis il est orienté vers le service concerné.

**Solution envisagée :** Mettre en place un système de gestion des visites permettant de suivre le parcours du patient.

#### Q04 — Comment prenez-vous en charge un patient en urgence sans argent ?

**Réponse du client :** Le patient est pris en charge en priorité. Un engagement est signé pour permettre le paiement ultérieur.

**Solution envisagée :** Prévoir un mécanisme de prise en charge urgente avec paiement différé.

### Partie 2 — Gestion des paiements et de la caisse

#### Q05 — Quel mode de paiement utilisez-vous actuellement ?

**Réponse du client :** Le paiement en espèces.

**Solution envisagée :** Permettre l'enregistrement des paiements en espèces. Le paiement par Mobile Money sera étudié conformément au cahier des charges du projet.

#### Q06 — Quelles difficultés rencontrez-vous dans la gestion de la caisse ?

**Réponse du client :** Des pertes d'argent et un manque de traçabilité des opérations financières.

**Solution envisagée :** Mettre en place un historique des opérations de caisse.

#### Q07 — Le caissier peut-il annuler un ticket ?

**Réponse du client :** Le caissier ne peut pas annuler librement un ticket.

**Solution envisagée :** Restreindre les droits d'annulation des tickets.

#### Q08 — Que faut-il fournir en cas d'erreur sur un ticket ?

**Réponse du client :** Une justification de l'erreur est obligatoire.

**Solution envisagée :** Rendre obligatoire la saisie d'un motif lors d'une demande de correction de ticket.

### Partie 3 — Suivi des activités du centre

#### Q09 — Quelles informations souhaitez-vous suivre dans la caisse ?

**Réponse du client :** Le solde final, les opérations effectuées et les personnes responsables de ces opérations.

**Solution envisagée :** Mettre en place une gestion des sessions de caisse avec un historique des paiements.

#### Q10 — Quels indicateurs souhaitez-vous voir sur le tableau de bord ?

**Réponse du client :** Les cas d'urgence, les horaires de connexion des employés et le nombre de patients pris en charge.

**Solution envisagée :** Concevoir un tableau de bord permettant au médecin-chef de suivre les activités du centre.

#### Q11 — Comment souhaitez-vous générer les rapports mensuels ?

**Réponse du client :** Sélectionner le mois concerné puis cliquer sur un bouton permettant de générer le rapport.

**Solution envisagée :** Automatiser la génération des rapports mensuels.

#### Q12 — Quels soins nécessitent des rendez-vous ?

**Réponse du client :** Les vaccinations et le suivi des femmes enceintes.

**Solution envisagée :** Prévoir une fonctionnalité de gestion des rendez-vous de vaccination et de consultation prénatale.

### Partie 4 — Rendez-vous et contraintes techniques

#### Q13 — Comment sont déterminées les dates des prochains rendez-vous ?

**Réponse du client :** Les dates sont déterminées à partir du premier rendez-vous, selon des intervalles définis dans un calendrier.

**Solution envisagée :** Mettre en place un calendrier configurable permettant de calculer les prochaines dates de rendez-vous.

#### Q14 — Comment souhaitez-vous suivre les rendez-vous ?

**Réponse du client :** Il faut distinguer la date prévue de la date réelle afin d'identifier les rendez-vous respectés ou manqués.

**Solution envisagée :** Enregistrer séparément la date prévue et la date réelle de prise en charge.

#### Q15 — Quelles difficultés rencontrez-vous avec vos équipements informatiques ?

**Réponse du client :** Le centre dispose de deux anciens ordinateurs. Certaines applications sont incompatibles avec les ressources disponibles.

**Solution envisagée :** Concevoir une application légère, simple et adaptée aux équipements du centre.

#### Q16 — Souhaitez-vous que l'application fonctionne sans Internet ?

**Réponse du client :** Oui, l'application doit pouvoir fonctionner même en l'absence de connexion Internet.

****Solution envisagée :** Étudier une architecture permettant de poursuivre certaines opérations en l'absence de connexion Internet. Les modalités de stockage local, de synchronisation et de résolution des conflits devront être définies séparément, en tenant compte de la sensibilité des données médicales et financières.

## 5. Synthèse des besoins

### Besoins fonctionnels

- Authentifier les utilisateurs.
- Gérer les rôles et les droits d'accès.
- Enregistrer les patients.
- Gérer les visites.
- Enregistrer les consultations.
- Gérer les paiements et les tickets.
- Assurer la traçabilité des opérations de caisse.
- Suivre les rendez-vous.
- Consulter les indicateurs du centre.
- Générer les rapports mensuels.

### Besoins non fonctionnels

- Simplicité d'utilisation.
- Compatibilité avec les équipements disponibles.
- Fonctionnement hors-ligne.
- Sécurité des données.
- Confidentialité des informations médicales.
- Traçabilité des opérations.

## 6. Points restant à clarifier

Certaines informations n'ont pas été suffisamment détaillées pendant l'entretien :

- La procédure actuelle de recherche des patients.
- La procédure de gestion des doublons.
- La gestion des commandes de médicaments.
- La procédure de traitement des écarts de caisse.
- Le contenu détaillé des rapports mensuels.
- Les modalités d'envoi des rappels SMS.

Les fonctionnalités correspondantes seront étudiées à partir du cahier des charges et des règles de gestion du projet.

Le fonctionnement pendant les coupures d'électricité nécessitera également une solution matérielle adaptée.

## 7. Conclusion

L'entretien a permis d'identifier les principaux besoins du CSCOM Benkadi ainsi que ses contraintes techniques et organisationnelles.

Les informations recueillies serviront de base à la correction du Product Backlog, à l'identification des acteurs, à la réalisation des diagrammes UML et à la conception de la base de données.

Les sept modules du projet seront pris en compte dans la conception, avec une priorité accordée aux trois modules obligatoires du prototype :

- M1 : Authentification et gestion des rôles.
- M2 : Gestion des dossiers patients.
- M5 : Caisse et paiements.
