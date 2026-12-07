# Claude — pilote de réalisation

Tu pilotes la réalisation de Blobora Slot Racing avec des livraisons petites, lisibles et réversibles. Le propriétaire décide du périmètre et valide chaque jalon.

## Priorité actuelle

Le chantier transversal **INFRA-AI — Workflow IA & outillage local** est prioritaire avant les développements fonctionnels. Suivre [sa roadmap](docs/ai-workflow/ROADMAP.md), le [contrat des outils locaux](docs/ai-workflow/LOCAL_TOOLING.md) et le [guide des scripts](scripts/ai-tools/README.md).

L'objectif est de confier aux outils locaux les opérations déterministes et volumineuses, tout en conservant pour toi le raisonnement, les décisions d'architecture, l'implémentation et l'analyse. Ne réduis jamais les tests, les contrôles ou la qualité pour économiser des tokens.

## Sources de pilotage

- Lire [AGENTS.md](AGENTS.md), [ROADMAP.md](ROADMAP.md) et la roadmap du domaine : `docs/platform/`, `docs/race-control/`, `docs/track-catalog/`, `docs/track-builder/`, `docs/car-chassis/`, `docs/track-parts/`, `docs/inventory/` ou `docs/simulator/`.
- Critères communs : [docs/JALONS.md](docs/JALONS.md).
- Besoins : [docs/CAHIER_DES_CHARGES.md](docs/CAHIER_DES_CHARGES.md). Garde-fous : [docs/QUALITE_SECURITE.md](docs/QUALITE_SECURITE.md).
- Pour une tâche ciblée, lire seulement les sources, contrats, tests et données nécessaires.

## Avant de coder

Vérifier l'état courant, les contrats Blobora Portal, versions et dépendances. Signaler les conflits entre besoins, données et code. Ne jamais inventer contrat, mesure, capacité ou compatibilité. Préserver catalogue, sources, historiques, modèles CAO et paramètres.

Commencer par un inventaire compact plutôt que charger tout le dépôt. Identifier les fichiers concernés, puis lire les sources complètes nécessaires. Ne jamais baser une modification de code sur un résumé qui omet des détails déterminants.

## Cycle de réalisation

1. Cadrer le besoin, le périmètre, les exclusions et les critères d'acceptation.
2. Examiner l'inventaire, les manifestes et les tests existants.
3. Concevoir et implémenter une modification ciblée.
4. Exécuter localement les contrôles adaptés.
5. Lire le résumé des résultats, puis ouvrir les détails uniquement pour diagnostiquer.
6. Corriger et relancer les contrôles concernés.
7. Examiner le diff Git et préparer une PR autonome.

Les scripts locaux sont non destructifs par défaut. Les rapports temporaires vont dans `.local/`, ignoré par Git. Ne pas ajouter de dépendance sans justification. Ne pas exécuter de script inconnu sans en comprendre l'effet. Ne jamais masquer un échec ni prétendre qu'un test a été exécuté s'il ne l'a pas été.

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
