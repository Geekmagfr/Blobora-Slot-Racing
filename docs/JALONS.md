# Jalons et critères de livraison

La [roadmap maître](../ROADMAP.md) fixe les identifiants actuels ; les roadmaps par domaine détaillent les composants.

## Fiche de jalon
- Identifiant, résultat utilisateur, domaine et composants.
- État : proposé, en cours, en revue, validé, différé.
- Hors périmètre, dépendances et décisions à obtenir.
- Critères observables, données et sources.
- Contrôles qualité/sécurité, limites et preuves.
- Niveau : documentation, simulation logicielle, test numérique, test matériel, validation physique.

## J0 — Intégration Portal
Découvrir le vrai contrat du portail : modules, navigation, activation, authentification, stockage, traductions et installation. Aucun contrat inventé ; aucune donnée existante supprimée ou migrée implicitement.

## J1 — Identité et permissions
Définir les rôles et actions autorisées ; contrôler côté serveur et isoler les organisations. Réutiliser les services Portal.

## J2 — Contrôle de piste et sessions de course

**Architecture convenue :**
1. **Blobora Portal** administre les référentiels (pilotes, véhicules, profils, paramètres, utilisateurs, organisations, permissions, historique et résultats) et reste source de vérité des données administratives.
2. **Open Lap** reste une application autonome. Sa logique protocole/métier peut être étudiée ou réutilisée après audit ; son interface n'est pas remplacée. https://github.com/tkem/openlap
3. **Blobora Race** est la PWA dédiée à la conduite des sessions en direct : préparation, départ, chronométrage, tours, secteurs, classement et événements.

**Services indépendants des interfaces :** transport BLE, protocole Control Unit Carrera, domaine de course, moteur de session/télémétrie, adaptateurs Portal/Open Lap.

**Critères :**
- Étudier Web Bluetooth et les navigateurs/appareils cibles ; expliquer clairement les modes dégradés.
- Ne pas supposer que tous les navigateurs mobiles prennent en charge BLE.
- Confirmer par tests matériels les capacités et seuils firmware décrits dans l'étude Open Lap.
- Séparer transport, protocole, logique métier et interfaces.
- Protéger côté service les commandes sensibles.
- Respecter Apache-2.0, les copyrights, NOTICE éventuels et signaler les modifications si du code Open Lap est repris.
- Distinguer simulation logicielle, test BLE sur adaptateur, test Control Unit et validation sur piste réelle.

État initial : étude et spécification présentes ; réalisation et validation matérielle à établir. La documentation ne vaut pas validation du jalon.

## J3 — Inventaire
Articles, catégories, quantités, état, références, compatibilités et emplacements. Comparer au module Stock Portal. Séparer possédé, disponible, requis et prêté.

## J4 — Catalogue
Préserver le registre. Périmètre exhaustif actif : plateforme physique Carrera 1:24, utilisée par DIGITAL 124, DIGITAL 132 et EVOLUTION ; les voitures DIGITAL 132 sont à l'échelle 1:32. Voir [roadmap catalogue](track-catalog/ROADMAP.md).

## J5 à J13
- J5 Builder 2D : placement, connexions, fermeture et bilan de pièces validées.
- J6 Stock/partage : besoins, inventaire et permissions.
- J7 Ergonomie 2D/tactile : sélection, rotation, zoom, clavier et accessibilité.
- J8 Vue 3D dérivée du modèle validé ; le rendu n'est pas une preuve physique.
- J9 Relief/environnement : dimensions, pentes, collisions et sources fiables.
- J10 Interopérabilité : formats, licences, fidélité et maintenance.
- J11 Génération locale déterministe, avec validation géométrique.
- J12 Gestion associative via les référentiels Portal.
- J13 Simulation : modèle explicite, paramètres mesurés et calibration.

Claude prépare une PR par objectif et rapporte les vérifications réellement exécutées. Le propriétaire valide le jalon. Après validation seulement, ChatGPT met à jour mini-site et changelog. Une réorganisation documentaire ne valide aucun jalon applicatif.
