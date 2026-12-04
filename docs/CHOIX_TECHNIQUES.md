# Choix Techniques et Stratégie Hors-Ligne — Projet SiraSanté

**Équipe :** SiraCare (Groupe 2)  
**Client :** CSCOM Benkadi — Commune VI, Bamako  
**Module :** Projet Tutoré 3 · Licence 3 Génie Logiciel (ITMA Bamako)  

---

## 1. Architecture et Choix Techniques (Stack)

Les choix technologiques répondent directement aux contraintes matérielles et réseau du CSCOM Benkadi (2 ordinateurs anciens, smartphones Android d'entrée de gamme avec 2 Go de RAM, coupures d'électricité et connexion 4G instable) :

| Composant | Technologie retenue | Justification par rapport aux contraintes du terrain |
| :--- | :--- | :--- |
| **Application Mobile (Terrain)** | **Flutter (Dart)** | Application native fluide sur Android 8+ (2 Go de RAM), interface simple et réactive permettant d'enregistrer un patient en moins de 2 minutes. |
| **Interface Web (Postes fixes)** | **HTML5 / CSS3 / JavaScript léger** (ou React/Vue optimisé) | Pages ultra-légères (**< 1 Mo**) adaptées aux anciens ordinateurs du centre et à une connexion 4G partagée. |
| **API & Back-end** | **Node.js (Express)** ou **Python (FastAPI) / PHP (Laravel)** | API REST légère et rapide, échangeant des données au format JSON compact pour économiser la bande passante. |
| **Base de données Serveur** | **PostgreSQL** (ou MySQL) | Fiabilité transactionnelle (ACID) indispensable pour la caisse, les stocks pharmaceutiques (FEFO) et l'intégrité des dossiers patients. |
| **Base de données Locale (Hors-ligne)** | **SQLite** (mobile) & **IndexedDB** (navigateur web) | Stockage local embarqué, rapide et sans configuration, permettant de travailler à 100 % sans Internet. |
| **Sécurité & Confidentialité** | **HTTPS, Hashage Bcrypt, JWT, RBAC** | Chiffrement des mots de passe, contrôle d'accès strict selon les **6 rôles** et journalisation des actions sensibles (Module M1). |

---

## 2. Stratégie « Hors-Ligne d'Abord » (Offline-First)

Pour permettre aux agents du CSCOM de travailler même en cas de coupure de réseau ou d'électricité (groupe électrogène intermittent), le système repose sur 4 mécanismes clés :

### A. Stockage local prioritaire
* Toutes les opérations critiques (enregistrement d'un patient, recherche dans la base locale, création d'une visite, consultation, encaissement en espèces) sont enregistrées **immédiatement dans la base locale** (`SQLite` sur mobile / `IndexedDB` sur navigateur).
* L'interface affiche en permanence un indicateur visuel d'état : **Vert (Synchronisé)** ou **Orange (Mode hors-ligne — X opérations en attente)**.

### B. Identifiants uniques décentralisés (UUID v4)
* Chaque enregistrement créé hors-ligne (patient, visite, consultation, ticket, paiement) reçoit un **identifiant universel unique (`UUID v4`)** généré directement sur l'appareil.
* **Avantage :** Deux postes (ex. l'accueil et la caisse) travaillant simultanément sans Internet ne peuvent jamais générer le même identifiant ni écraser les données de l'autre lors de la reconnexion.

### C. File d'attente de synchronisation (Sync Queue)
* Chaque création ou modification effectuée hors-ligne est ajoutée dans une table locale `sync_queue` contenant : `id_operation`, `table_cible`, `payload_json`, `horodatage_local (timestamp)` et `statut (EN_ATTENTE / SYNCHRONISE)`.
* Dès que la connexion 4G ou le réseau local revient, un service en arrière-plan envoie automatiquement les opérations par paquets vers l'API serveur dans l'ordre chronologique, sans perte ni doublon.

### D. Horodatage et résolution des conflits (Règle RG12)
* Chaque enregistrement comporte un champ `updated_at` (horodatage précis à la seconde).
* **Règle de résolution (Last-Write-Wins) :** Si deux agents modifient la même fiche patient hors-ligne avant la synchronisation, le serveur compare les horodatages et conserve **la modification la plus récente**.
* **Traçabilité (RG12) :** L'ancienne version écrasée n'est pas perdue : le conflit est automatiquement enregistré dans le journal d'audit (`JOURNAL_ACTION`) avec l'identifiant des deux utilisateurs et les valeurs modifiées, permettant au médecin-chef ou à l'administrateur de le vérifier.
