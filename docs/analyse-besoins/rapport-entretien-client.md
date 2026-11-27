# Rapport d'entretien client — Projet SiraSanté

## 1. Informations générales

- **Nom du projet :** SiraSanté
- **Équipe :** SiraCare
- **Établissement concerné :** CSCOM Benkadi, Commune VI, Bamako
- **Client :** Dr Fatoumata Coulibaly, médecin-chef
- **Formation :** Licence 3 Génie Logiciel
- **Établissement de formation :** ITMA Bamako
- **Module :** Projet Tutoré 3
- **Objectif de l'entretien :** Recueillir les besoins du CSCOM Benkadi, comprendre les difficultés rencontrées par le personnel et identifier les fonctionnalités nécessaires à la conception du système SiraSanté.

## 2. Questions, réponses et conclusions

Les questions ci-dessous sont organisées en quatre groupes thématiques. Chaque question présente la réponse recueillie pendant l'entretien et la conclusion de notre équipe, c'est-à-dire la solution que nous envisageons de mettre en place dans SiraSanté.

# GROUPE 1 — Utilisateurs, accueil et dossier patient

## Question 1 — Quels sont les profils des personnes qui utiliseront l'application ?

**Réponse du client :**

Les principaux utilisateurs sont les agents de réception, les prestataires de soins (infirmiers et sages-femmes), le médecin-chef ainsi que les responsables ayant besoin des rapports destinés au ministère.

**Conclusion et solution envisagée :**

Nous allons mettre en place un système d'authentification avec plusieurs profils d'utilisateurs. Chaque utilisateur disposera d'un accès adapté à ses responsabilités. Cela permettra de sécuriser les informations et de mieux organiser le travail du personnel.

**Module concerné :** M1 — Authentification et gestion des rôles.

## Question 2 — Quelles informations doivent être enregistrées dans le dossier d'un patient ?

**Réponse du client :**

Les informations mentionnées par le client sont : le nom, le prénom, l'âge ou la date de naissance, le sexe, l'adresse, le numéro de téléphone et au moins un numéro de contact.

**Conclusion et solution envisagée :**

Nous allons créer une fiche patient numérique contenant ces informations. Chaque patient disposera d'un dossier identifiable et consultable par les utilisateurs autorisés.

**Module concerné :** M2 — Gestion du dossier patient.

## Question 3 — Comment les agents retrouvent-ils actuellement le dossier d'un patient ?

**Réponse du client :**

Les notes d'entretien ne précisent pas exactement la méthode actuellement utilisée pour rechercher un dossier. Le client a toutefois exprimé le besoin de disposer des informations des patients et de faciliter leur prise en charge.

**Conclusion et solution envisagée :**

Nous allons prévoir une fonction de recherche permettant de retrouver un patient à partir de son nom, de son prénom, de son numéro de téléphone ou de son identifiant. Cette fonctionnalité permettra de faciliter le travail de la réception et de réduire le temps de recherche.

**Module concerné :** M2 — Gestion du dossier patient.

## Question 4 — Que doit faire l'agent lorsqu'il trouve plusieurs patients ayant le même nom ou des informations similaires ?

**Réponse du client :**

Les informations recueillies ne précisent pas la procédure exacte à suivre lorsqu'un doublon est détecté. Les informations d'identification du patient ont cependant été précisées pendant l'entretien.

**Conclusion et solution envisagée :**

Nous allons prévoir un mécanisme de détection des doublons potentiels. Lorsqu'un nouvel enregistrement présente des informations similaires à un dossier existant, le système affichera une alerte afin que l'agent puisse vérifier avant de créer un autre dossier.

**Module concerné :** M2 — Gestion du dossier patient.

# GROUPE 2 — Parcours et prise en charge du patient

## Question 5 — Quel est le parcours d'un patient depuis son arrivée au CSCOM jusqu'à sa prise en charge ?

**Réponse du client :**

Le patient passe d'abord par la réception. Sa situation est vérifiée, notamment concernant l'assurance ou le ticket à prendre avant la prestation. Il est ensuite orienté vers le service concerné.

**Conclusion et solution envisagée :**

Nous allons mettre en place une gestion de l'accueil permettant d'enregistrer l'arrivée du patient, de vérifier sa situation et de faciliter son orientation vers le service approprié.

**Modules concernés :** M2 — Dossier patient, M3 — Consultations et M5 — Caisse.

## Question 6 — Comment prendre en charge un patient en urgence qui n'a pas les moyens de payer immédiatement ?

**Réponse du client :**

Le client a expliqué qu'en situation d'urgence, il faut d'abord sauver la vie du patient, conformément à la déontologie de la santé. Un document ou un engagement doit être signé pour permettre la régularisation de la situation financière par la suite.

**Conclusion et solution envisagée :**

Nous allons prévoir une procédure exceptionnelle de prise en charge des urgences sans paiement préalable. Cette opération devra être enregistrée avec le motif et les informations nécessaires à son suivi et à la régularisation du paiement.

**Modules concernés :** M3 — Consultations et M5 — Caisse.

## Question 7 — Quels sont les moyens de paiement utilisés au CSCOM et quelles difficultés rencontrez-vous ?

**Réponse du client :**

Le client a indiqué que les paiements sont actuellement effectués en espèces et que le centre n'utilise pas encore le Mobile Money. Il a également signalé des pertes d'argent et un manque de traçabilité des opérations de caisse.

**Conclusion et solution envisagée :**

Nous allons mettre en place un système d'enregistrement des paiements permettant de conserver les informations sur chaque transaction, de suivre les recettes et d'identifier les opérations effectuées par les utilisateurs.

**Module concerné :** M5 — Gestion de la caisse.

## Question 8 — Comment gérer l'annulation ou la correction d'un ticket en cas d'erreur ?

**Réponse du client :**

Le client a expliqué que l'annulation d'un ticket peut entraîner une perte d'argent. Le caissier ne doit donc pas pouvoir annuler librement un ticket. En cas d'erreur, une justification obligatoire est nécessaire.

**Conclusion et solution envisagée :**

Nous allons limiter les droits d'annulation des tickets. Toute annulation ou correction devra comporter un motif et être soumise à une autorisation. Les opérations seront conservées dans un historique afin de garantir leur traçabilité.

**Module concerné :** M5 — Gestion de la caisse.

# GROUPE 3 — Caisse, consultations et rendez-vous

## Question 9 — Comment se déroule la clôture quotidienne de la caisse et que faire en cas d'écart ?

**Réponse du client :**

Le client souhaite connaître le solde final de la caisse, assurer la traçabilité des opérations du début jusqu'à la fin et pouvoir identifier les personnes ayant effectué les opérations. Les détails complets de la procédure actuelle de clôture n'ont pas été précisés.

**Conclusion et solution envisagée :**

Nous allons prévoir une fonction de clôture journalière permettant de calculer les recettes enregistrées, de comparer le montant attendu au montant réellement disponible et de demander une justification en cas d'écart.

**Module concerné :** M5 — Gestion de la caisse.

## Question 10 — Quelles informations le médecin-chef souhaite-t-il consulter en priorité pour savoir ce qui se passe dans le centre ?

**Réponse du client :**

Le client souhaite disposer d'un tableau de bord permettant de visualiser les urgences, les temps de connexion des employés et le nombre de patients pris en charge.

**Conclusion et solution envisagée :**

Nous allons créer un tableau de bord présentant les indicateurs importants du CSCOM, notamment le nombre de patients pris en charge, les urgences et les informations de connexion du personnel. Cela permettra au médecin-chef d'avoir une meilleure visibilité sur les activités du centre.

**Module concerné :** M6 — Rapports et tableau de bord.

## Question 11 — Quelles informations doivent apparaître dans les rapports mensuels destinés au ministère ?

**Réponse du client :**

Le client souhaite faciliter la production des rapports destinés au ministère. Il veut pouvoir choisir un mois et cliquer sur une fonction « Générer le rapport » pour obtenir les informations nécessaires sur les activités du centre. Il a également indiqué que les rapports doivent contenir les informations importantes sur les activités.

**Conclusion et solution envisagée :**

Nous allons prévoir une fonctionnalité de génération des rapports mensuels. L'utilisateur pourra sélectionner une période et obtenir un rapport regroupant les données disponibles sur les activités du CSCOM. La liste exacte des informations exigées devra être confirmée avec le client.

**Module concerné :** M6 — Rapports et tableau de bord.

## Question 12 — Comment organiser les consultations et les rendez-vous, notamment pour les femmes enceintes et les vaccinations ?

**Réponse du client :**

Le client souhaite intégrer un calendrier de consultations configurable depuis l'administration. Les rendez-vous concernent principalement les vaccinations et le suivi des grossesses. Il souhaite également distinguer la date de planification de la date réelle de consultation.

**Conclusion et solution envisagée :**

Nous allons mettre en place un calendrier configurable pour organiser les rendez-vous de vaccination et le suivi des femmes enceintes. Le système enregistrera séparément la date prévue et la date réelle de consultation afin de faciliter le suivi.

**Modules concernés :** M3 — Consultations et M7 — Rappels.

# GROUPE 4 — Suivi, rappels, technique et autres besoins

## Question 13 — Comment organiser les rappels et le suivi des patients ayant un rendez-vous de vaccination ou de grossesse ?

**Réponse du client :**

Le client souhaite organiser les rendez-vous de vaccination et de grossesse. Les dates suivantes peuvent être calculées à partir de la première date, selon des intervalles configurables. Il souhaite également pouvoir identifier les patients qui respectent leurs rendez-vous et ceux qui ne se présentent pas. Le moyen exact d'envoi des rappels et leur contenu restent à préciser.

**Conclusion et solution envisagée :**

Nous allons prévoir un système de suivi des rendez-vous permettant d'enregistrer les dates prévues, de distinguer les rendez-vous honorés et manqués et de faciliter le suivi des patients. Un mécanisme de rappels pourra être étudié et validé avec le client.

**Modules concernés :** M3 — Consultations et M7 — Rappels SMS.

## Question 14 — Quelles sont les difficultés techniques rencontrées avec les ordinateurs et les applications utilisées au CSCOM ?

**Réponse du client :**

Le client a signalé que le centre dispose de deux anciens ordinateurs et que certaines applications sont incompatibles avec les ressources disponibles. Il a également évoqué des ralentissements et des interruptions du fonctionnement du système.

**Conclusion et solution envisagée :**

Nous allons privilégier une solution légère, simple à utiliser et adaptée aux capacités des ordinateurs disponibles. Nous devrons tenir compte des contraintes matérielles du CSCOM lors du choix des technologies.

**Module concerné :** Tous les modules — contraintes techniques transversales.

## Question 15 — Comment assurer le fonctionnement du système en cas de coupure d'électricité ou d'Internet ?

**Réponse du client :**

Le client souhaite que le système puisse continuer à fonctionner même en cas de coupure d'Internet ou d'électricité. Il a insisté sur l'importance de ne pas interrompre les activités du centre à cause de ces problèmes.

**Conclusion et solution envisagée :**

Nous allons étudier une solution permettant de continuer certaines opérations localement sans connexion Internet, avec une synchronisation lorsque la connexion sera rétablie. Pour les coupures d'électricité, une solution matérielle adaptée, comme une alimentation de secours, devra être étudiée. Le fonctionnement sans électricité ne peut pas être garanti par le logiciel seul.

**Module concerné :** Tous les modules — continuité du service et infrastructure.

## Question 16 — Comment gérez-vous actuellement les médicaments et les commandes de la pharmacie ?

**Réponse du client :**

Une question concernant la gestion des médicaments et les commandes a été abordée pendant l'entretien, mais les notes recueillies sont incomplètes. Le détail de la procédure actuelle n'a donc pas pu être établi.

**Conclusion et solution envisagée :**

Nous envisageons d'étudier une fonctionnalité permettant de suivre les médicaments et les quantités disponibles. Cependant, les règles de gestion du stock, les commandes et les alertes devront être précisées avec le client avant de définir les fonctionnalités définitives.

**Module concerné :** M4 — Gestion de la pharmacie et du stock.

## 3. Synthèse des besoins identifiés

À partir des réponses recueillies, notre équipe a identifié les principaux besoins suivants :

| Domaine | Besoins identifiés | Module |
|---|---|---|
| Utilisateurs | Comptes et accès selon les responsabilités | M1 |
| Dossier patient | Enregistrement, recherche et détection des doublons | M2 |
| Accueil | Enregistrement et orientation des patients | M2 / M3 |
| Urgences | Prise en charge exceptionnelle avec suivi du paiement | M3 / M5 |
| Consultations | Enregistrement et suivi des consultations | M3 |
| Rendez-vous | Calendrier pour la vaccination et la grossesse | M3 |
| Rappels | Suivi des rendez-vous et rappels à étudier | M7 |
| Pharmacie | Suivi des médicaments et des commandes à préciser | M4 |
| Caisse | Paiements, corrections, traçabilité et clôture | M5 |
| Tableau de bord | Suivi des urgences, des connexions et des patients | M6 |
| Rapports | Génération des rapports mensuels | M6 |
| Technique | Solution adaptée aux anciens ordinateurs et aux interruptions | Transversal |

## 4. Conclusion générale

L'entretien avec le médecin-chef du CSCOM Benkadi nous a permis de mieux comprendre les difficultés rencontrées dans la gestion quotidienne du centre et les besoins liés à son informatisation.

Les principales difficultés identifiées concernent la gestion des dossiers patients, la recherche des informations, le suivi des consultations et des rendez-vous, la traçabilité des opérations de caisse, la production des rapports et les contraintes techniques liées aux équipements et aux interruptions d'électricité et d'Internet.

Pour répondre à ces besoins, notre équipe SiraCare propose de concevoir le système SiraSanté autour de sept modules : l'authentification et la gestion des rôles, le dossier patient, les consultations, la pharmacie et le stock, la caisse, les rapports et le tableau de bord, ainsi que les rappels SMS.

Les réponses recueillies constituent la base de notre analyse des besoins. Elles seront transformées en User Stories dans le Product Backlog. Les éléments qui n'ont pas été suffisamment précisés seront soumis à des questions complémentaires afin d'éviter toute mauvaise interprétation.

## 5. Points à clarifier avec le client

Certains sujets nécessitent des informations complémentaires :

1. Quelle procédure exacte faut-il suivre lorsqu'un doublon de patient est détecté ?
2. Quels sont les critères de priorité des patients en cas d'affluence ou d'urgence ?
3. Quelles informations précises doivent apparaître dans les rapports mensuels destinés au ministère ?
4. Quel moyen de rappel le CSCOM souhaite-t-il utiliser et à quel moment les rappels doivent-ils être envoyés ?
5. Comment fonctionne exactement la gestion des médicaments et des commandes ?
6. Quelles solutions matérielles sont disponibles pour faire face aux coupures d'électricité ?
7. Quelles sont les règles précises de clôture et de justification des écarts de caisse ?

## 6. Exploitation des résultats

Les besoins identifiés dans ce rapport serviront à construire le Product Backlog du projet SiraSanté.

Chaque besoin sera transformé en User Story avec des critères d'acceptation permettant de vérifier le fonctionnement attendu. Les priorités seront proposées par l'équipe et devront être discutées avec le client.

Ce rapport constitue une base de travail pour la suite de l'analyse et de la conception du système SiraSanté.
