# SiraSanté — Backend Django (Module M1)

Prototype du module M1 de SiraSanté : authentification, création des comptes du personnel et gestion des rôles.

## 1. Prérequis

- Python 3.10 ou plus récent
- Windows PowerShell ou terminal
- Connexion Internet pour installer les dépendances

## 2. Installation sous Windows PowerShell

Depuis le dossier du projet :

```powershell
cd backend
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Si PowerShell bloque l'activation de l'environnement :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Ouvrir ensuite : http://127.0.0.1:8000/

## 3. Première configuration

1. Créer un superutilisateur.
2. Se connecter à http://127.0.0.1:8000/admin/.
3. Vérifier le rôle métier du compte administrateur.
4. Utiliser un compte médecin-chef pour accéder à la création des comptes du personnel.
5. Se déconnecter puis tester les accès selon les rôles.

## 4. Fonctionnalités M1

- US01 : authentification des utilisateurs et hachage des mots de passe.
- US02 : création des comptes du personnel avec attribution d'un rôle.
- US03 : contrôle des accès selon le rôle de l'utilisateur.
- Désactivation : un compte inactif ne peut plus se connecter.

## 5. Tests

Depuis le dossier `backend` :

```powershell
python manage.py check
python manage.py test accounts
```

Les tests vérifient notamment l'authentification, la création des comptes, les doublons et les restrictions d'accès.

## 6. Sécurité

- Les mots de passe sont hachés par Django.
- Les pages sensibles sont protégées selon le rôle.
- Ne jamais utiliser de vraies données de patients dans GitHub.
- Avant tout déploiement, configurer une clé secrète sécurisée, désactiver DEBUG et mettre en place HTTPS ainsi qu'une base de données adaptée.

Ce projet est un prototype de développement local.