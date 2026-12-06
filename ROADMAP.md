# Blobora Slot Racing — Feuille de route

Cette feuille décrit l'ordre de livraison. Un élément prévu ou à étudier n'est pas une fonction disponible. L'état du catalogue et ses critères de complétude figurent dans [shared/track-catalog/README.md](shared/track-catalog/README.md).

## Fondations existantes

Le dépôt contient un registre Carrera sourcé, avec des références confirmées et des réconciliations de catalogue. Le périmètre exhaustif actif porte sur la plateforme physique Carrera 1:24, utilisée par DIGITAL 124, DIGITAL 132 et EVOLUTION. Les voitures DIGITAL 132 sont à l'échelle 1:32; leurs rails appartiennent à cette plateforme 1:24. Il ne faut pas confondre l'échelle des voitures avec celle des rails.

## Jalons applicatifs — progression

### J0 — Intégration visible dans Blobora Portal
Afficher Blobora SR dans le portail, avec sa propre entrée dans le menu latéral et une page d'accueil fonctionnelle. Examiner d'abord les conventions du dépôt Portal : découverte/activation des modules, navigation, authentification, rôles, migrations, traductions et Stock.  
**Acceptation :** le module est détecté selon le contrat existant, l'entrée et ses liens fonctionnent, l'accès est autorisé par le portail et le français est la langue initiale.

### J1 — Rôles et périmètre
Définir les permissions lecteur, gestionnaire et administrateur en réutilisant le noyau. Distinguer consultation, modification et administration; vérifier les droits côté serveur et l'isolation des organisations.

### J2 — Inventaire
Créer et consulter des articles, catégories, quantités, état, références, compatibilités et emplacements. Inclure rails, voitures, pièces, alimentation, manettes, adaptateurs et accessoires. Examiner le module Stock du portail avant réutilisation. Distinguer quantité possédée, requise, disponible et prêtée.

### J3 — Catalogue de rails utilisable
Stabiliser schéma, unités, profils de gamme, niveaux de validation et ports géométriques. Préserver le catalogue existant. Commencer par les rails Carrera de la plateforme 1:24 nécessaires à DIGITAL 132. Les pièces incomplètes ne sont pas prêtes pour un placement exact.

### J4 — Conception 2D
Créer, modifier et enregistrer un circuit avec des pièces validées. Afficher échelle, dimensions, nombre de pièces, longueurs estimées et erreurs de fermeture. Les incompatibilités doivent être explicites; ne jamais inventer une correction géométrique.

### J5 — Stock et partage des circuits
Relier le circuit à un stock réel ou à un inventaire théorique. Exporter une liste de pièces et partager selon les permissions. Distinguer clairement les pièces possédées des pièces requises.

### J6 — Ergonomie 2D et tactile
Améliorer sélection, déplacement, rotation, annulation/rétablissement, zoom, clavier et gestes tactiles. Garder les interactions accessibles et compréhensibles.

### J7 — Vue 3D
Construire une visualisation dérivée de la géométrie validée. Ajouter caméra, zoom, rotation et commandes souris/clavier/tactile. Évaluer la manette et prévoir un mode de secours. Mesurer les performances.

### J8 — Relief et environnement réel
Modéliser élévations, pentes et inclinaisons lorsque des limites fiables sont disponibles. Considérer l'espace d'une pièce, les meubles et les décors 3D après maîtrise des formats, licences et unités.

### J9 — Échange et interopérabilité
Évaluer les formats ouverts et logiciels existants selon fidélité, licence, documentation et maintenabilité. Choisir les formats avant d'implémenter import/export.

### J10 — Génération locale
Étudier un générateur déterministe fonctionnant localement sans modèle distant ni jetons. Contraintes possibles : pièces en stock, quantité, dimensions, longueur, voies et difficulté. Toute proposition passe le validateur géométrique.

### J11 — Gestion associative
Étudier les liens vers Adhérents et Cotisations du portail. Ne pas dupliquer la source de vérité sur membres et groupes.

### J12 — Simulation et fonctions avancées
Évaluer physique, grip, dérapage, commandes et accélération GPU après validation des fondations. La simulation n'est pas une promesse de réalisme sans modèle explicité, mesures et calibrage.

### J13 — Contrôle de piste et sessions de course
Connecter une piste physique Carrera DIGITAL 124/132 depuis un navigateur compatible via Web Bluetooth (adaptateur Carrera® Bluetooth Connect), en réutilisant ou adaptant la logique protocole et métier d'Open Lap (sous licence Apache-2.0, avec conservation des avis légaux et mentions de non-affiliation).  
**Périmètre fonctionnel :**
- **Liaison matérielle et détection firmware :** connexion/déconnexion BLE, lecture des trames Control Unit et vérification des seuils matériels (firmware 5331+ pour feux de départ et pace car, 5336+ pour secteurs intermédiaires S1/S2/S3 via Check Lane).
- **Commandes de piste :** séquence de départ, sortie/rappel de la pace car et activation du drapeau jaune.
- **Réglages véhicules :** configuration individuelle par voiture (vitesse maximale, force de freinage, capacité du réservoir) et suivi de consommation carburant.
- **Modes de jeu et télémétrie :** gestion des sessions (essais libres, qualifications au meilleur tour, courses au nombre de tours ou à la durée), chronométrage en direct, temps intermédiaires et annonces vocales d'événements.  
**Acceptation :** la couche protocole est isolée de l'interface du portail, les navigateurs non compatibles affichent un état dégradé explicite, les droits d'accès aux commandes de piste respectent les rôles du portail et les obligations de la licence Apache-2.0 sont documentées.

## Périmètres différés
Les autres familles de rails et échelles restent hors engagement exhaustif courant. Les fonctions de fabrication additive (loopings, adaptateurs, supports, châssis), les décors importés et les simulations restent des pistes à étudier dans [la liste dédiée](docs/FONCTIONS_DIFFEREES.md).

## Conditions de livraison
Chaque jalon a un objectif démontrable, des critères d'acceptation, un plan de contrôle adapté, une stratégie de compatibilité et une PR assez petite pour être revue. Toute dépendance de 3D, import ou simulation nécessite une étude des licences, performances, risques et modes dégradés.
