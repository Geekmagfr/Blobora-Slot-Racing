# Règles transversales pour les agents IA

Ce fichier définit les règles communes à tout agent intervenant dans Blobora Slot Racing. Les consignes spécialisées de Claude restent dans `CLAUDE.md`.

## Ordre de lecture

1. Ce fichier.
2. `README.md` et `ROADMAP.md` pour le périmètre et les priorités.
3. `docs/JALONS.md` et `docs/QUALITE_SECURITE.md`.
4. La roadmap du domaine concerné.
5. Le contexte ciblé du composant, s'il existe (`AI_CONTEXT.md`).
6. Les sources de code et données strictement nécessaires à la tâche.

Ne pas charger tout le dépôt par défaut. Commencer par un inventaire ou un manifeste, puis ouvrir les fichiers pertinents.

## Règles de réalisation

- Le dépôt, ses contrats, ses données et ses tests sont les sources de vérité.
- Ne jamais inventer une API, une dimension, une compatibilité, une preuve ou un résultat de test.
- Préserver les données, sources, historiques, modèles CAO et paramètres existants.
- Une tâche doit avoir un objectif, un périmètre, des critères d'acceptation et des vérifications explicites.
- Préférer des changements petits, réversibles et relisibles.
- Ne pas modifier ou supprimer des fichiers générés, historiques ou sources sans justification explicite.
- Ne pas ajouter de dépendance sans expliquer son utilité, sa licence et son coût de maintenance.
- Aucun jalon n'est validé sans revue et accord explicite du propriétaire.

## Traitements locaux et contexte IA

Les opérations répétitives, volumineuses ou déterministes doivent être exécutées localement lorsque cela réduit le bruit dans le contexte IA : inventaire, extraction, comptages, génération, lint, tests, validation de liens, géométrie et rapports.

L'agent reste responsable du raisonnement, de la conception, du code, de l'interprétation des anomalies et des décisions techniques. Un script local ne remplace ni la revue du code ni l'analyse des cas limites.

- Lire d'abord les résumés ; ouvrir les détails uniquement pour les anomalies utiles.
- Conserver les rapports volumineux et temporaires dans `.local/`, ignoré par Git.
- Ne jamais transmettre automatiquement à un service externe les fichiers ou rapports locaux.
- Les outils sont non destructifs par défaut. Toute écriture dans les sources exige une option explicite et une confirmation du périmètre.
- Ne jamais cacher un échec derrière un résumé « vert ».

## CI et qualification des changements

Suivre [la stratégie de validation continue](docs/CI-STRATEGY.md). Avant chaque PR, qualifier les changements : documentation, exemples/commandes, catalogue YAML/JSON, scripts, code, génération CAO ou PR mixte. Une PR rédactionnelle ne déclenche pas automatiquement les traitements FreeCAD, la génération géométrique ou les tests applicatifs. Les catalogues, schémas, scripts et exemples exécutables restent validés de manière ciblée. Distinguer contrôles numériques, simulation, prototype fabriqué et essais physiques ; aucun ne vaut preuve pour les autres. Une CI verte ne valide pas une décision d'architecture ou une dimension non mesurée. Rapporter les contrôles passés, échoués, ignorés, non applicables et manuels.

Voir [la stratégie de workflow IA](docs/ai-workflow/ROADMAP.md) et [les outils locaux](docs/ai-workflow/LOCAL_TOOLING.md).
