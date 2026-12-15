# SiraSanté G2 · M1 · US01 — Connexion

Cette livraison reprend le prototype 606c60a.
Sur la base e57fb4b, elle ajoute uniquement le dossier frontend/ avec ses cinq fichiers.

Le prototype complet est conservé séparément.

## 1. Lancement de l'application

Dans le terminal de VS Code, exécuter :

```powershell
py -m http.server 8021 --bind 127.0.0.1
```

Ouvrir dans Microsoft Edge :

http://127.0.0.1:8021/frontend/

Utiliser le serveur local pour permettre le fonctionnement des modules JavaScript et de Web Crypto.

Arrêter le serveur avec Ctrl+C.

## 2. Comptes de démonstration

Mot de passe commun : `SiraDemo!2026`

| Identifiant | Rôle | Rubrique autorisée |
|---|---|---|
| accueil.demo | Agent d'accueil | Réception |
| caisse.demo | Caissier | Caisse |
| chef.demo | Médecin-chef | Dossiers patients |

Ces comptes sont fictifs. Ne jamais utiliser de véritables identifiants ou mots de passe.

## 3. Fonctionnalités de US01

- Connexion avec un identifiant et un mot de passe.
- Vérification des identifiants.
- Affichage d'un message d'erreur en cas d'échec.
- Affichage et masquage du mot de passe.
- Affichage du menu selon le rôle.
- Refus des accès non autorisés.
- Déconnexion.

Les fonctionnalités de création des comptes (US02) et d'attribution des rôles (US03) ne font pas partie de cette livraison.

## 4. Organisation des fichiers

- index.html : structure de l'interface.
- styles.css : présentation graphique et adaptation aux écrans.
- app.js : gestion des interactions, navigation et contrôle des accès.
- auth-simulation.js : simulation de l'authentification et des sessions.
- README.md : documentation et procédure de test.

## 5. Tests à effectuer

1. Se connecter avec chacun des trois comptes fictifs.
2. Vérifier que le menu correspond au rôle connecté.
3. Ouvrir la rubrique autorisée.
4. Essayer d'accéder directement à une rubrique interdite.
5. Vérifier l'affichage du message « Accès refusé ».
6. Essayer un mot de passe incorrect.
7. Essayer un identifiant inconnu.
8. Vérifier les champs obligatoires.
9. Tester l'affichage et le masquage du mot de passe.
10. Tester la déconnexion.
11. Actualiser la page et vérifier que la session simulée disparaît.

## 6. Limites du prototype

L'authentification est actuellement simulée côté navigateur.

Les mots de passe sont vérifiés à l'aide de PBKDF2-SHA-256, avec des sels distincts et 600 000 itérations.

La session est conservée uniquement en mémoire.

Les contrôles côté navigateur ne constituent pas une véritable sécurité.

Les rubriques Réception, Caisse et Dossiers patients sont des espaces de démonstration, sans données réelles ni opérations métier.

## 7. Intégration future avec Django

- Remplacer l'authentification simulée par celle de Django.
- Utiliser la route POST /connexion/.
- Associer les champs aux paramètres username et password.
- Mettre en place la protection CSRF.
- Utiliser les sessions Django.
- Vérifier les rôles et les permissions côté serveur.
- Confirmer la route de déconnexion avec le développeur back-end.

## 8. Équipe

Projet : SiraSanté
Équipe : SiraCare
Groupe : G2
Sprint : 1
Module : M1
User Story : US01 — Connexion à l'application