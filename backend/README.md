# SiraSanté — Backend Django (Module M1)

Prototype initial du module M1 : authentification et gestion des rôles.

## Prérequis
- Python 3.10 ou plus récent
- Windows PowerShell ou terminal
- Connexion Internet pour installer Django

## Installation sous Windows PowerShell

```powershell
cd backend
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations accounts
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Si PowerShell bloque l'activation de l'environnement, exécuter dans cette fenêtre :
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Ouvrir ensuite http://127.0.0.1:8000/

## Première configuration
1. Créer le superutilisateur avec `createsuperuser`.
2. Se connecter à http://127.0.0.1:8000/admin/.
3. Dans Utilisateurs, vérifier le champ Rôle et attribuer `MEDECIN_CHEF` au compte administrateur utilisé pour la démonstration.
4. Se déconnecter puis se connecter à l'accueil.
5. Le médecin-chef peut créer des comptes depuis « Créer un compte du personnel ».

## Tests

```powershell
python manage.py test
```

## User stories couvertes dans ce prototype
- US01 : création d'un compte avec un rôle obligatoire.
- US02 : connexion et mot de passe haché par Django ; message d'erreur générique.
- US03 : la page médicale de démonstration est accessible uniquement au médecin-chef.
- US04 : un compte désactivé (`is_active=False`) ne peut plus se connecter. Le compte n'est pas supprimé, ce qui préserve son identité dans les opérations historiques.

## Important
- Ce projet est un prototype de développement local, pas encore prêt pour la production.
- Remplacer `SECRET_KEY`, désactiver `DEBUG`, configurer HTTPS et la base de données de production avant tout déploiement.
- Ne jamais mettre de vraies données de patients dans GitHub.
- Le rôle superutilisateur Django et le rôle métier SiraSanté sont deux notions distinctes.
