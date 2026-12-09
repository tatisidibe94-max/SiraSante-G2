# Choix techniques et architecture cible — Projet SiraSanté

**Équipe :** SiraCare (Groupe 2)  
**Client :** CSCOM Benkadi — Commune VI, Bamako  
**Module :** Projet Tutoré 3 — Licence 3 Génie Logiciel (ITMA Bamako)  
**Année universitaire :** 2026–2027

---

## 1. Objet du document

Ce document présente l'architecture technique retenue pour le prototype SiraSanté. Il distingue :

- les choix validés pour le prototype ;
- les éléments qui restent à concevoir ou à faire valider ;
- l'état actuel du code, qui peut ne pas encore correspondre entièrement à l'architecture cible.

L'objectif est de conserver une solution simple, cohérente avec le dépôt existant et adaptée aux contraintes du CSCOM Benkadi : deux anciens ordinateurs, une connexion 4G partagée et instable, des smartphones Android d'entrée de gamme et des coupures d'électricité.

## 2. Architecture retenue pour le prototype

L'architecture du prototype est une application web dont le rendu des pages est assuré par Django.

| Composant | Choix retenu | Rôle |
|---|---|---|
| Interface utilisateur | Django Templates, HTML, CSS et JavaScript | Afficher les pages et gérer les interactions côté navigateur. |
| Backend | Django (Python) | Gérer les requêtes, les règles métier, l'authentification, les permissions et l'accès aux données. |
| Base de données cible | PostgreSQL | Stocker les données centralisées du système. |
| Authentification | Système d'authentification Django et sessions | Gérer les connexions et les sessions des utilisateurs. |
| Gestion des mots de passe | Mécanisme de hachage fourni par Django | Ne jamais stocker les mots de passe en clair. |
| Contrôle d'accès | Permissions et contrôles côté serveur, organisés selon les rôles métier | Limiter chaque opération aux utilisateurs autorisés. |

**Flutter n'est pas retenu dans le périmètre actuel du prototype.** Aucune application mobile distincte ne sera développée dans cette architecture.

React, Vue, Node.js, FastAPI et Laravel ne font pas partie de la stack retenue pour ce prototype. Leur introduction nécessiterait une nouvelle décision d'architecture et une justification explicite.

### 2.1 Schéma logique

```text
Utilisateur
    |
    v
Navigateur web
    |
    v
Django Templates + HTML / CSS / JavaScript
    |
    v
Application Django
(authentification, permissions, règles métier)
    |
    v
Base de données PostgreSQL
```

Cette architecture évite de maintenir séparément une application frontend et une API dédiée lorsque le prototype n'en a pas besoin.

## 3. État actuel de l'implémentation

Le dépôt contient déjà une application Django avec des templates et le module M1 d'authentification.

À la date de cette révision :

- Django constitue le backend existant ;
- les pages sont rendues avec les templates Django ;
- le modèle utilisateur personnalisé et les contrôles de rôles de M1 existent ;
- les tests de M1 exécutés localement ont réussi (7 tests) ;
- la configuration actuelle du projet utilise SQLite.

**Écart à traiter :** PostgreSQL est la base cible retenue pour l'architecture du prototype, mais la configuration actuelle utilise SQLite. Le passage effectif à PostgreSQL devra faire l'objet d'une tâche distincte : configuration, variables d'environnement, migrations, tests et vérification des données. Il ne faut pas présenter PostgreSQL comme déjà connecté à l'application tant que cette migration n'a pas été réalisée et testée.

## 4. Sécurité et confidentialité

Les principes suivants s'appliquent au prototype :

- les mots de passe sont gérés par le système d'authentification Django et ne sont jamais enregistrés en clair ;
- les contrôles d'autorisation sont effectués côté serveur ;
- les rôles métier et les permissions associées doivent être définis dans une matrice validée ;
- les actions sensibles (comptes, dossiers patients, paiements, stock) devront être traçables ;
- les secrets et paramètres propres à chaque environnement ne doivent pas être inscrits en dur dans le dépôt ;
- `DEBUG` doit être désactivé et les paramètres de sécurité adaptés avant toute mise en service ;
- aucune donnée personnelle réelle de patient ne doit être publiée dans le dépôt GitHub.

Le code M1 utilise actuellement le mécanisme de hachage Django (PBKDF2 par défaut dans la configuration examinée). Le choix de Django est conservé ; il n'est pas nécessaire d'ajouter Bcrypt ou JWT simplement parce qu'ils figuraient dans une ancienne proposition.

## 5. Stratégie de fonctionnement hors-ligne : conception à poursuivre

Le fonctionnement hors-ligne est un besoin important compte tenu de l'instabilité de la connexion. Toutefois, la stratégie technique détaillée n'est pas considérée comme définitivement validée par le présent document.

Les points suivants doivent être étudiés et testés avant toute implémentation :

1. **Périmètre hors-ligne :** déterminer quelles fonctions peuvent réellement être utilisées sans connexion (par exemple, consultation d'informations déjà disponibles localement et saisie d'opérations en attente).
2. **Stockage local :** comparer les solutions adaptées au navigateur et aux postes du CSCOM. Le choix entre IndexedDB et une autre solution doit être documenté.
3. **Synchronisation :** définir le protocole d'envoi, les accusés de réception, les reprises après échec et la prévention des doublons.
4. **Conflits :** ne pas appliquer automatiquement une règle « Last-Write-Wins » aux dossiers patients, paiements ou mouvements de stock. Les conflits sensibles doivent être détectés, conservés et soumis à une règle métier validée.
5. **Traçabilité :** conserver l'identité de l'utilisateur, l'opération, les dates utiles et le résultat de la synchronisation.
6. **Sécurité locale :** protéger les données stockées sur les appareils et définir leur durée de conservation.
7. **Tests :** simuler les pertes de connexion, les interruptions pendant une synchronisation et les modifications concurrentes.

Les UUID peuvent être étudiés pour identifier de façon unique les opérations créées hors-ligne. Leur adoption et le format des messages de synchronisation restent à spécifier.

**Limite importante :** le mode hors-ligne peut répondre à une coupure Internet, mais il ne garantit pas le fonctionnement pendant une coupure d'électricité. La continuité électrique (onduleur, batterie ou groupe électrogène) relève d'une mesure matérielle distincte à étudier avec le CSCOM.

## 6. Contraintes du terrain à prendre en compte

La conception et les tests devront tenir compte des contraintes suivantes :

- ordinateurs anciens et ressources limitées ;
- connexion 4G partagée et instable ;
- smartphones Android d'entrée de gamme utilisés par le personnel ;
- coupures d'électricité et disponibilité limitée du groupe électrogène ;
- nécessité de limiter le volume de données échangées ;
- confidentialité des informations médicales et financières.

Les performances devront être mesurées sur les équipements disponibles ou sur des configurations représentatives. Les objectifs chiffrés (taille maximale des pages, temps de réponse, durée de saisie) ne doivent pas être présentés comme garantis avant d'avoir été testés.

## 7. Décisions restant à valider

| Sujet | État |
|---|---|
| Application web Django Templates | Retenu pour le prototype |
| Backend Django | Retenu pour le prototype |
| PostgreSQL comme base cible | Retenu ; connexion effective à réaliser et tester |
| Absence d'application Flutter séparée | Retenue pour le périmètre actuel |
| Rôles métier et matrice de permissions | À harmoniser avec les besoins et le client |
| Fonctions utilisables hors-ligne | À définir |
| Stockage local et synchronisation | À concevoir et tester |
| Gestion des conflits | À définir ; aucun écrasement automatique des données sensibles |
| Mesures de continuité électrique | À étudier avec le CSCOM |

---

## 8. Règle de mise à jour

Toute évolution de la stack (ajout d'un frontend séparé, d'une application mobile, d'une API indépendante ou d'une nouvelle base de données) doit être justifiée, discutée par l'équipe et documentée avant son implémentation.
