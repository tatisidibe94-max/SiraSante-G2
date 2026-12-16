# SiraSanté G2 — M1 — Connexion du personnel

Équipe SiraCare · Licence 3 Génie Logiciel · ITMA Bamako

L’interface US01 utilise les vues et formulaires de Django 5.2 du backend M1 (référence 2935af2). Les pages US02 et US03 partagent le menu, l’en-tête et les messages de base.html.

## Accès

| Route Django | Chemin | Condition |
| --- | --- | --- |
| login | /connexion/ | Public. Une session ouverte propose un retour à l’accueil. |
| home | / | Utilisateur connecté |
| logout | /deconnexion/ | Utilisateur connecté. GET affiche la confirmation et POST ferme la session. |
| create_account | /comptes/nouveau/ | Superutilisateur uniquement |
| medical_demo | /dossier-medical/demo/ | Rôle MEDECIN_CHEF uniquement |

Le statut de superutilisateur et le rôle métier sont indépendants. Un médecin-chef ordinaire ne peut pas créer de comptes. Les rubriques Réception et Caisse restent des indications sans lien. La zone médicale est une démonstration sans dossiers réels.

## Fonctionnement

- Le formulaire envoie username, password, le jeton CSRF et, le cas échéant, next à SiraLoginView. Django valide les identifiants, gère la session et choisit la redirection. En cas d’échec, le message générique apparaît une seule fois.
- L’accueil affiche le prénom ou, à défaut, l’identifiant. Les liens suivent les permissions des vues. Une requête anonyme vers une page protégée mène à la connexion. Un utilisateur connecté sans autorisation reçoit une réponse 403.
- Dans accounts/static/accounts/, css/styles.css gère la présentation. js/app.js commande uniquement la visibilité du mot de passe et le menu mobile (jusqu’à 760 px).
- La création de compte conserve PersonnelCreationForm, ses erreurs et son message de succès. Les contrôles d’accès restent côté serveur.

## Démarrage local sous PowerShell

Depuis la racine du dépôt, avec Python installé et disponible dans le terminal, exécuter les commandes suivantes. Si nécessaire, remplacer python par py ou par le chemin de python.exe.

```powershell
Set-Location backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py runserver
```

Ouvrir http://127.0.0.1:8000/connexion/ et arrêter le serveur avec Ctrl+C. Sur une base locale vide, utiliser la commande suivante pour créer un administrateur fictif.

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Dans /admin/, attribuer le rôle souhaité au compte. Pour vérifier les deux accès avec le même compte, choisir Médecin-chef. Créer ensuite des comptes ordinaires via /comptes/nouveau/. Les données de la base de test Django disparaissent à la fin des tests.

## Vérification de l’interface

1. Ouvrir une page protégée sans session. Tester un mot de passe incorrect, puis une connexion valide. Vérifier la destination et recharger la page.
2. Comparer les liens et les accès directs avec le tableau pour ACCUEIL, CAISSIER, MEDECIN_CHEF et un superutilisateur.
3. Tester la création d’un compte et un doublon. Vérifier les messages.
4. Annuler puis confirmer la déconnexion. Vérifier que l’accueil exige à nouveau la connexion.
5. Sur ordinateur et mobile, contrôler les champs, le bouton de visibilité, les cartes et le menu. Sur petit écran, vérifier aussi la fermeture du menu avec Échap.
