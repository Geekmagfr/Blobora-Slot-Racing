# Blobora Slot Racing — feuille de route maître

Chaque domaine possède une roadmap spécialisée. Les sous-projets ne sont pas nécessairement des applications ou dépôts séparés.

## Priorité transversale — INFRA-AI

**Workflow IA & outillage local : priorité avant les développements fonctionnels.** Ce chantier ne prend pas de numéro J et ne décale pas J0 à J13.

Il met en place les règles agents, les outils locaux reproductibles, les rapports compacts, les validations et l'automatisation qualité. Claude reste responsable de la conception, du code et de l'analyse ; les scripts locaux exécutent les opérations déterministes. La qualité, les tests et la revue ne sont jamais sacrifiés pour économiser des tokens.

- [Roadmap INFRA-AI](docs/ai-workflow/ROADMAP.md)
- [Contrat des outils locaux](docs/ai-workflow/LOCAL_TOOLING.md)
- [Scripts disponibles](scripts/ai-tools/README.md)

**A0 est réalisé :** règles communes, documentation, inventaire local, tests et garde-fou d'écriture dans `.local/`. La prochaine priorité est A1 : socle CLI partagé et validations documentaires. Les développements fonctionnels restent secondaires, sauf exception explicite pour une correction urgente ou une exploration isolée.

## Principes

- Le dépôt et ses données versionnées restent la source de vérité.
- Une spécification n'est pas une fonction implémentée.
- Un jalon n'est terminé qu'après critères vérifiables, revue et validation explicite du propriétaire.
- Distinguer documentation, simulation logicielle, test numérique, test matériel et validation physique.
- Préserver catalogue, provenance, modèles 3D, paramètres et historiques. Ne pas déplacer les répertoires sans nécessité.

## Progression des jalons

| ID | Jalon | Domaine | Progression connue |
|---|---|---|---|
| J0 | Intégration dans Blobora Portal | Plateforme | À réaliser ; contrat Portal à vérifier |
| J1 | Identité, rôles et permissions | Plateforme | À cadrer avec Portal |
| J2 | Contrôle de piste et sessions de course | Race Control | Spécification existante ; réalisation et validation matérielle à établir |
| J3 | Inventaire du matériel | Inventaire | À réaliser |
| J4 | Catalogue physique et données géométriques | Catalogue | Base existante ; consolidation en cours |
| J5 | Builder de circuits 2D | Builder | À réaliser |
| J6 | Stock et partage des circuits | Inventaire/Builder | À réaliser |
| J7 | Ergonomie 2D et tactile | Builder | À réaliser |
| J8 | Visualisation 3D | Builder | À étudier |
| J9 | Relief et environnement réel | Builder | À étudier |
| J10 | Échange et interopérabilité | Plateforme/Builder | À étudier |
| J11 | Génération locale de circuits | Builder | À étudier |
| J12 | Gestion associative | Plateforme/Inventaire | À étudier |
| J13 | Simulation et fonctions avancées | Simulation | À étudier |

Aucun jalon applicatif n'est déclaré validé par les travaux INFRA-AI.

## Roadmaps spécialisées

| Domaine | Roadmap |
|---|---|
| Plateforme | [docs/platform/ROADMAP.md](docs/platform/ROADMAP.md) |
| Contrôle de piste | [docs/race-control/ROADMAP.md](docs/race-control/ROADMAP.md) |
| Catalogue de rails | [docs/track-catalog/ROADMAP.md](docs/track-catalog/ROADMAP.md) |
| Builder | [docs/track-builder/ROADMAP.md](docs/track-builder/ROADMAP.md) |
| Châssis et voitures | [docs/car-chassis/ROADMAP.md](docs/car-chassis/ROADMAP.md) |
| Pièces de piste | [docs/track-parts/ROADMAP.md](docs/track-parts/ROADMAP.md) |
| Inventaire | [docs/inventory/ROADMAP.md](docs/inventory/ROADMAP.md) |
| Simulation | [docs/simulator/ROADMAP.md](docs/simulator/ROADMAP.md) |

## Correspondance des identifiants

L'ancien J13 devient le nouveau J2. Les anciens J2 à J12 sont décalés de +1 ; J0 et J1 restent inchangés.

| Ancien | Nouveau | Sujet |
|---|---|---|
| J0 | J0 | Intégration portail |
| J1 | J1 | Rôles et permissions |
| J13 | J2 | Contrôle de piste et sessions |
| J2 | J3 | Inventaire |
| J3 | J4 | Catalogue |
| J4 | J5 | Conception 2D |
| J5 | J6 | Stock et partage |
| J6 | J7 | Ergonomie 2D/tactile |
| J7 | J8 | Vue 3D |
| J8 | J9 | Relief/environnement |
| J9 | J10 | Interopérabilité |
| J10 | J11 | Génération locale |
| J11 | J12 | Gestion associative |
| J12 | J13 | Simulation |

Dans les références historiques, préciser « ancien Jx ». Les nouvelles PR/issues utilisent uniquement les identifiants actuels.

## Niveaux de validation

- **Documenté** : sources, dimensions et règles décrites.
- **CAO générée** : fichier produit de façon reproductible.
- **Contrôle numérique** : solides, dimensions, collisions et maillages vérifiés.
- **Prototype imprimé** : pièce réellement fabriquée, matériau et paramètres consignés.
- **Essai physique** : ajustement et fonctionnement testés sur composants réels.
- **Validé** : critères satisfaits et décision humaine enregistrée.

Chaque jalon documente résultat, périmètre, exclusions, dépendances, critères d'acceptation, données/sources, contrôles qualité, limites et preuves. Ne pas démarrer un jalon fonctionnel sans accord distinct du propriétaire.
