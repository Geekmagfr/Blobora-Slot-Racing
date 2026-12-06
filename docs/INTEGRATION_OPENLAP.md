# Étude d'intégration : Open Lap dans Blobora Slot Racing

Ce document synthétise l'analyse de licence, le découpage technique, l'inventaire fonctionnel et la mise à jour de la feuille de route pour l'intégration de briques d'[Open Lap](https://github.com/tkem/openlap) dans [Blobora-Slot-Racing](https://github.com/Geekmagfr/Blobora-Slot-Racing).

---

## 1. Analyse de licence et obligations légales

Le dépôt **Open Lap** est publié sous licence **Apache-2.0**.

### Ce qu'autorise la licence Apache 2.0
- **Utilisation commerciale et privée** : utilisation du code à titre personnel ou commercial.
- **Modification** : modification du code source et création d'œuvres dérivées.
- **Distribution** : redistribution du code original ou modifié, y compris dans un projet sous une autre licence compatible (MIT, BSD, propriétaire, etc.).
- **Octroi de brevets** : licence accordée par les contributeurs sur leurs brevets pertinents couverts par leurs contributions.
- **Sous-licence** : intégration dans des œuvres soumises à d'autres conditions sous réserve de respecter les obligations de la licence Apache 2.0.

### Conditions et limites à respecter dans `Blobora-Slot-Racing`
- **Compatibilité de licence** : vérifier que la licence retenue pour `Blobora-Slot-Racing` reste compatible avec les fichiers repris (conformément à la règle du dépôt : *« ne pas ajouter de licence ou de dépendance sous licence incompatible sans décision du propriétaire »*).
- **Conservation des mentions légales** : conserver les en-têtes de copyright d'origine (`Copyright (c) 2016-2026 Thomas Kemmer`), le texte de la licence Apache 2.0 et tout fichier `NOTICE` éventuel dans les portions reprises.
- **Traçabilité des modifications** : indiquer clairement dans les fichiers modifiés qu'ils ont été altérés par rapport à l'original.
- **Pas de garantie ni de responsabilité** : le logiciel est fourni « en l'état », sans garantie expresse ou implicite.
- **Marques tierces (Carrera®)** : la licence Apache 2.0 n'accorde aucun droit sur les marques. Conserver une mention explicite précisant que **Carrera®** et **Carrera AppConnect®** sont des marques déposées et qu'il n'existe aucune affiliation ni approbation officielle de Carrera Toys GmbH.

---

## 2. Parties pertinentes d'Open Lap à réutiliser

Plutôt que de reprendre l'application complète sous Angular/Ionic/Cordova, seule la **logique métier TypeScript** liée au matériel Carrera DIGITAL 124/132 est pertinente pour un module intégré à **Blobora Portal**.

### À retenir
1. **Communication Bluetooth LE et protocole Carrera** :
   - Connexion Web Bluetooth côté navigateur moderne (Chrome/Edge) vers l'adaptateur **Carrera® Bluetooth Connect**.
   - Encodage et décodage des trames de la **Control Unit** (tours, secteurs S1/S2/S3 via Check Lane, feux de départ, drapeau jaune, pace car).
   - Gestion des seuils de firmware connus (**5331+** pour feux de départ et pace car, **5336+** pour la Check Lane).
2. **Paramétrage et gestion des voitures** :
   - Profils individuels par véhicule (vitesse maximale, force de freinage, capacité du réservoir).
   - Structures de données de sessions (essais libres, qualifications, courses aux tours ou au temps).
3. **Terminologie française (i18n)** :
   - Extraction ciblée des clés françaises d'Open Lap comme référence lexicale pour harmoniser le vocabulaire métier du slot racing Carrera.

### À écarter
- **L'enveloppe Angular / Ionic / Cordova** (`angular.json`, `config.xml`, composants UI), incompatible avec l'architecture modulaire de **Blobora Portal**.
- **La conception de circuits 2D et la gestion de stock**, déjà couvertes par `Blobora-Slot-Racing`.

---

## 3. Découpage technique et plan d'intégration

### Architecture cible (4 briques isolées de l'UI)
1. **Transport BLE (`ble-transport`)** : abstraction Web Bluetooth (connexion, maintien, reconnexion, gestion des états dégradés si navigateur non compatible ou adaptateur absent).
2. **Protocole & télémétrie Control Unit (`carrera-cu-protocol`)** : encodage des commandes, décodage des notifications entrantes et contrôle des versions de firmware.
3. **Modèles & règles métier (`race-domain`)** : structures de données (voitures, pilotes, sessions) et calculs purs (meilleur tour, écarts, consommation carburant) sans dépendance au DOM.
4. **Service unique exposé au portail (`CarreraTrackService`)** : interface minimaliste (`connect()`, `disconnect()`, `onTelemetry()`, `setCarConfig()`, `triggerPaceCar()`) respectant les permissions de **Blobora Portal**.

### Découpage en petites PR
- **PR 1 — Mentions légales & socle** : ajout de l'avis Apache-2.0, des copyrights d'origine (`Thomas Kemmer`, 2016–2026) et des mentions de non-affiliation **Carrera®**.
- **PR 2 — Modèles et protocole pur** : extraction des types et du codec Control Unit avec tests unitaires sans matériel.
- **PR 3 — Adaptateur Web Bluetooth** : implémentation de la couche transport navigateur derrière l'interface de service.
- **PR 4 — Intégration UI dans Blobora Portal** : exposition de l'état de connexion et des commandes de piste en français, filtrées selon les rôles du portail.

---

## 4. Inventaire des fonctions, logiques métier et usages

### Fonctions techniques
- Connexion, maintien, reconnexion et fermeture BLE avec **Carrera® Bluetooth Connect**.
- Lecture des passages de ligne et des secteurs intermédiaires (**S1**, **S2**, **S3** via **Check Lane**).
- Envoi des commandes Control Unit : feux de départ, **pace car**, **drapeau jaune**, paramètres véhicule.
- Vérification de compatibilité firmware (**5331+** et **5336+**).
- Synthèse vocale d'événements de course (meilleur tour, carburant bas, changements d'état).

### Logique métier
- **Modes de session** : essais libres, qualifications (meilleur tour), course au nombre de tours ou à la durée.
- **Calculs de télémétrie** : chronométrage au tour, temps intermédiaires, écarts, classement et meilleur tour.
- **Gestion carburant** : consommation selon la capacité du réservoir configurée et alertes de niveau bas.
- **Profils véhicules** : réglage individuel de la vitesse maximale, du freinage et du réservoir par voiture.

### Possibilités utilisateur dans Blobora Portal
- Connecter/déconnecter la piste depuis le navigateur avec retour explicite sur l'état de liaison.
- Sélectionner et piloter une session de roulage (départ, pace car, drapeau jaune).
- Configurer individuellement chaque voiture engagée.
- Suivre le chronométrage en direct, les secteurs S1/S2/S3, les alertes carburant et les annonces vocales.
- Utiliser l'ensemble en français par défaut dans le respect des rôles lecteur, gestionnaire et administrateur du portail.

---

## 5. Sources d'inspiration fonctionnelle et ergonomique

Au-delà de la réutilisation technique du code open source d'Open Lap, des idées fonctionnelles, ergonomiques ou de scénarios de course pourront être inspirées de solutions reconnues de gestion de course slot racing (sans reprise de code propriétaire ni atteinte aux droits associés) :
- **[SmartRace](https://www.smartrace.de/)** : ergonomie des écrans de course, gestion des pilotes/voitures, pénalités, événements de piste et suivi télémétrique.
- **[Cockpit-XP](https://cockpit-xp.de/)** : richesse des scénarios de course, gestion avancée des stands/ravitaillements, statistiques détaillées et personnalisation des écrans de contrôle.
