# SiraSanté G2 — M1 — US01 : Connexion

## 1. Présentation

Cette livraison remplace le prototype HTML/CSS/JavaScript initial par une interface intégrée à l'architecture Django de SiraSanté.

Elle concerne uniquement US01 : Connexion à l'application.

## 2. Technologies utilisées

- Django Templates : génération des interfaces.
- HTML5 : structure des pages.
- CSS3 : présentation graphique et adaptation aux écrans.
- JavaScript natif : interactions visuelles.
- Django : authentification, sessions et contrôle des accès côté serveur.

## 3. Organisation des fichiers

```text
backend/
├── accounts/
│   └── static/
│       └── accounts/
│           ├── css/
│           │   └── styles.css
│           └── js/
│               └── app.js
└── templates/
    ├── base.html
    └── accounts/
        ├── login.html
        ├── home.html
        └── confirm_logout.html
```

## 4. Fonctionnalités

- Formulaire de connexion avec identifiant et mot de passe.
- Affichage des erreurs de connexion.
- Protection CSRF des formulaires.
- Affichage et masquage du mot de passe.
- Accueil personnalisé selon l'utilisateur connecté.
- Navigation adaptée au rôle.
- Gestion de l'affichage lorsqu'une session est déjà ouverte.
- Confirmation de déconnexion.
- Interface adaptée aux ordinateurs et aux appareils mobiles.

## 5. Rôles pris en charge

| Rôle | Rubrique |
|---|---|
| Agent d'accueil | Réception |
| Caissier | Caisse |
| Médecin-chef | Dossiers patients |

Les fonctionnalités métier non encore développées sont signalées par la mention « À venir ».

## 6. Intégration avec Django

Les templates utilisent les routes Django suivantes :

- `home` : accueil.
- `login` : connexion.
- `logout` : déconnexion.
- `medical_demo` : démonstration de l'accès médical, si disponible.

L'authentification et les autorisations sont gérées côté serveur. JavaScript intervient uniquement dans les interactions visuelles.

## 7. Lancement de l'application

Après intégration du backend Django et installation de ses dépendances, depuis le dossier `backend`, exécuter :

```powershell
python manage.py migrate
python manage.py runserver
```

Ouvrir ensuite l'adresse locale indiquée par Django dans le navigateur.

Les comptes de test doivent être créés dans la base de données Django.

## 8. Tests de validation

- Vérifier la connexion avec chacun des trois rôles.
- Vérifier le refus des identifiants incorrects.
- Vérifier la personnalisation du menu.
- Vérifier le refus des accès non autorisés côté serveur.
- Tester la visibilité du mot de passe.
- Vérifier la conservation de la session après actualisation.
- Tester la confirmation de déconnexion.
- Vérifier l'impossibilité d'accéder aux pages protégées après déconnexion.
- Tester l'affichage sur ordinateur et mobile.

## 9. État et limites de la livraison

Les interfaces ont été développées et testées avec un backend Django de référence dans un environnement local isolé.

L'intégration avec le backend définitif de l'équipe et la validation complète des critères d'acceptation restent nécessaires.

La création des comptes (US02) et l'attribution des rôles (US03) ne font pas partie de cette contribution.

L'ancien prototype est conservé dans l'historique Git.

## 10. Informations du projet

- **Projet :** SiraSanté
- **Équipe :** SiraCare
- **Groupe :** G2
- **Sprint :** 1
- **Module :** M1
- **User Story :** US01 — Connexion à l'application