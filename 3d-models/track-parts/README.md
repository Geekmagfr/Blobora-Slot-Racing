# Track Parts — BLOBORA Slot Racing

Bibliothèque paramétrique de pièces de circuit imprimables en 3D : pistes, raccords, courbes, transitions, loopings, ponts, supports et renforts.

Cible initiale : voitures 1:32 et rails Carrera DIGITAL 132 (rails à l'échelle 1:24 selon le catalogue Carrera). Les accessoires Carrera 1:43 servent de références de conception, pas de géométrie à agrandir aveuglément. Toute compatibilité doit être mesurée et testée.

## Source de vérité des rails

Le catalogue physique des rails est désormais partagé à l'échelle du projet dans [`/shared/track-catalog/`](../../shared/track-catalog/README.md). Les outils Builder, les validateurs de circuit et les projets CAO doivent référencer ce catalogue plutôt que maintenir des copies locales.

Ce dossier reste dédié aux modèles paramétriques imprimables et à leur validation mécanique. Les modèles peuvent référencer un `piece_id` du catalogue partagé.

## Démarrage IA
Lire `AGENTS.md`, puis `ai/PROJECT_CONTEXT.md`, `ai/CONSTRAINTS.md`, `ai/DATA_PROVENANCE.md`, `ai/DESIGN_RULES.md`, `ai/SOURCE_ANALYSIS.md` et `ai/VALIDATION_PROTOCOL.md`.

## Sources et données
- Inventaire des sources : [SOURCES.md](SOURCES.md)
- Analyse et prochaines tâches : [ai/SOURCE_ANALYSIS.md](ai/SOURCE_ANALYSIS.md)
- Dimensions Carrera documentées : [specs/carrera/track-dimensions.yaml](specs/carrera/track-dimensions.yaml)

Les sources CAO paramétriques et leurs paramètres sont les sources de vérité. STL/3MF sont des exports dérivés.
