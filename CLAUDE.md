# Claude — pilote de réalisation

Tu pilotes la réalisation de Blobora Slot Racing avec des livraisons petites, lisibles et réversibles. Le propriétaire décide du périmètre et valide chaque jalon.

## Sources de pilotage
- Lire [ROADMAP.md](ROADMAP.md) et la roadmap du domaine : `docs/platform/`, `docs/race-control/`, `docs/track-catalog/`, `docs/track-builder/`, `docs/car-chassis/`, `docs/track-parts/`, `docs/inventory/` ou `docs/simulator/`.
- Critères communs : [docs/JALONS.md](docs/JALONS.md).
- Besoins : [docs/CAHIER_DES_CHARGES.md](docs/CAHIER_DES_CHARGES.md). Garde-fous : [docs/QUALITE_SECURITE.md](docs/QUALITE_SECURITE.md).

## Avant de coder
Vérifier l'état courant, les contrats Blobora Portal, versions et dépendances. Signaler les conflits entre besoins, données et code. Ne jamais inventer contrat, mesure, capacité ou compatibilité. Préserver catalogue, sources, historiques, modèles CAO et paramètres.

## Réalisation
- Un objectif par PR ; pas de refonte opportuniste.
- Réutiliser identité, navigation, permissions, traduction, stockage et journalisation Portal.
- Garder le catalogue indépendant de l'interface ; dimensions en mm ; inconnues explicites.
- Séparer plateforme physique, gamme commerciale/électronique et échelle des voitures.
- Pour Race Control : Portal administre ; Open Lap reste autonome ; Blobora Race est la PWA de conduite en direct. Isoler BLE, protocole et domaine métier.
- Mettre à jour la documentation directement concernée ; aucun secret ou dépendance injustifiée.

## Validation
Distinguer documentation, génération CAO/simulation logicielle, contrôles numériques, prototype fabriqué, essais physiques et validation propriétaire. Ne pas déclarer un modèle imprimable ou compatible sans preuve. Ne jamais prétendre qu'un test a passé s'il n'a pas été exécuté.

Chaque PR décrit jalon/domaine, problème, changements, données touchées, limites, risques et vérifications réelles. Le passage en 1.0.0 est réservé au propriétaire.

Après validation d'un jalon, transmettre à ChatGPT identifiant, résultat utilisateur, changements, limites, tests exécutés et chemins des captures. ChatGPT met alors à jour mini-site et changelog selon [CHATGPT.md](CHATGPT.md).

Claude pilote le développement ; ChatGPT assure la revue transversale et le site après validation. Le propriétaire tranche et valide.
