# SiraSanté-G2 — Projet Tutoré 3

## 1. Présentation du projet

SiraSanté est un système d'information destiné à améliorer la gestion administrative, médicale et financière du CSCOM Benkadi, situé en Commune VI à Bamako.

Ce projet est réalisé par le groupe G2 dans le cadre du Projet Tutoré 3 en Licence 3 Génie Logiciel à l'ITMA Bamako, pour l'année universitaire 2026–2027.

Le système vise à faciliter le travail du personnel du centre de santé, améliorer le suivi des patients et renforcer la traçabilité des opérations administratives, médicales et financières.

## 2. Équipe SiraCare

| Membre | Rôle au Sprint 0 |
|---|---|
| Fatoumata Idrissa Sidibe | Product Owner |
| Hawa Diallo | Développeuse |
| Fatoumata B. Diakite | Scrum Master |
| Soulaymane Fomba | Développeur |

## 3. Objectifs du projet

SiraSanté poursuit les objectifs suivants :

- Informatiser la gestion des dossiers patients.
- Faciliter le suivi des consultations et des visites.
- Assurer la traçabilité des tickets et des paiements.
- Améliorer la gestion des médicaments et du stock.
- Faciliter la production des rapports et le suivi des activités.
- Prévoir un fonctionnement adapté aux interruptions de connexion Internet.

## 4. Modules fonctionnels

Le système est organisé autour de sept modules :

- **M1 — Authentification et gestion des rôles :** gestion des comptes utilisateurs, connexion et contrôle des accès.
- **M2 — Gestion des dossiers patients :** recherche, création, consultation et suivi des dossiers patients.
- **M3 — Gestion des consultations :** enregistrement des consultations, suivi médical et prescriptions.
- **M4 — Pharmacie et stock :** gestion des produits, des lots et des mouvements de stock.
- **M5 — Caisse et paiements :** gestion des tickets, encaissements et opérations de caisse.
- **M6 — Rapports et tableau de bord :** consultation des indicateurs et production des rapports.
- **M7 — Rappels SMS :** gestion des rappels destinés aux patients.

Les modules obligatoires du prototype sont M1, M2 et M5. Les sept modules sont pris en compte dans l'analyse et la conception du système.

La présence d'un module dans cette liste ne signifie pas nécessairement que son développement est terminé.

## 5. Architecture technique retenue

Le prototype repose sur une architecture web centralisée.

| Composant | Technologie |
|---|---|
| Interface utilisateur | Django Templates, HTML, CSS et JavaScript |
| Backend | Django (Python) |
| Base de données cible | PostgreSQL |
| Authentification | Système d'authentification Django avec sessions |

L'interface est intégrée au projet Django à l'aide des templates. Aucun frontend React, Vue ou aucune application mobile Flutter séparée n'est prévu dans le périmètre actuel.

**État de l'implémentation :** le projet Django utilise actuellement SQLite dans son environnement de développement. PostgreSQL est la base de données cible retenue ; sa configuration et sa validation dans l'application restent à réaliser.

## 6. Fonctionnement hors-ligne

Le fonctionnement en contexte de connexion instable constitue une exigence importante du projet, compte tenu des contraintes du CSCOM Benkadi.

Les mécanismes de stockage local, de synchronisation et de gestion des conflits restent à concevoir et à tester.

Les données médicales et financières ne doivent pas être écrasées automatiquement lors de la résolution d'un conflit.

Le fonctionnement hors-ligne face à une coupure Internet doit également être distingué de la continuité électrique, qui dépend des équipements disponibles au centre.

## 7. Organisation du dépôt

Le dépôt contient notamment :

- `docs/sprint-0/` : documents de lancement du projet, charte d'équipe et questions client.
- `docs/analyse-besoins/` : rapport d'entretien et Product Backlog.
- `docs/conception/` : diagrammes et documents de conception.
- `backend/` : application Django, configuration du projet, applications métier, templates et migrations.

L'interface web est développée directement dans l'application Django. Il n'existe donc pas de frontend indépendant à maintenir dans un dossier `frontend/` pour l'architecture actuelle.

## 8. Méthode de travail

L'équipe utilise une approche Scrum allégée comprenant une phase d'analyse, une phase de conception et deux mini-sprints.

- **Communication :** WhatsApp.
- **Suivi des tâches :** GitHub Projects.
- **Daily Scrum :** 20 h, horaire proposé.

Le code source et les documents du projet sont suivis avec Git et hébergés sur GitHub.

Les modifications doivent être réalisées sur des branches de travail dédiées, puis vérifiées avant leur intégration dans la branche principale.

## 9. Confidentialité et sécurité

La confidentialité des informations des patients constitue une exigence essentielle.

- Aucune donnée personnelle réelle de patient ne doit être publiée sur GitHub.
- Les mots de passe ne doivent jamais être stockés en clair.
- Les accès aux fonctionnalités doivent être contrôlés côté serveur.
- Les opérations sensibles doivent pouvoir être tracées.
- Les secrets et paramètres de production ne doivent pas être enregistrés dans le dépôt.

## 10. État du projet

SiraSanté est un prototype académique en cours de conception et de développement.

Les fonctionnalités, règles métier et choix techniques doivent être vérifiés par rapport aux besoins recueillis auprès du client et aux contraintes réelles du CSCOM Benkadi.

Les fonctionnalités non encore développées ou testées ne doivent pas être considérées comme opérationnelles.