# Workflow IA & outillage local — priorité transversale

**Identifiant : INFRA-AI**  
**Nature : chantier transversal prioritaire, hors numérotation J0–J13.**

Ce chantier précède les développements fonctionnels des domaines. Il ne modifie pas les identifiants existants et ne valide aucun jalon applicatif.

## Objectif

Construire un environnement de développement reproductible dans lequel Claude (ou un autre agent) se concentre sur la conception, l'implémentation et l'analyse, tandis que les outils locaux exécutent les opérations déterministes, répétitives ou volumineuses.

La réduction des tokens doit venir d'une meilleure sélection et synthèse du contexte, jamais de la suppression du raisonnement, des tests, de la documentation ou de la revue.

## Priorité et phases

| Phase | Priorité | Livrable | État |
|---|---|---|---|
| A0 | Immédiate | Règles agents, architecture documentaire, inventaire local testé | **Terminé dans cette PR** |
| A1 | Haute | Socle CLI, rapports JSON/Markdown, validation des liens et documents | À réaliser |
| A2 | Haute | Outils catalogue, références Carrera et cohérence des données | À réaliser |
| A3 | Haute | Outillage CAO/maillage FreeCAD/STL | À réaliser |
| A4 | Moyenne | Tests, simulateurs, rapports ciblés par domaine | À réaliser |
| A5 | Moyenne | CI GitHub Actions et contrôles de PR | À réaliser |

A0 est un socle initial et volontairement minimal ; A1 étend le contrat aux validateurs documentaires et aux rapports communs. Les phases A2 et A3 seront conçues après inspection des données et logiciels réellement présents.

## A0 — critères de sortie

- Règles transversales documentées dans `AGENTS.md`.
- Consignes Claude et ChatGPT alignées sur les mêmes sources de vérité.
- Workflow et contrat de sécurité documentés dans `docs/ai-workflow/`.
- Répertoire `.local/` exclu du versionnement.
- Premier outil d'inventaire local, sans dépendance tierce.
- Rapport JSON compact et reproductible.
- Écriture des rapports limitée à `.local/`.
- Tests automatisés couvrant les cas nominaux et les erreurs.
- Commandes d'exécution et de test documentées.

## Livrables

- [Règles agents](../../AGENTS.md).
- [Spécification des outils locaux](LOCAL_TOOLING.md).
- [Guide et commandes des scripts](../../scripts/ai-tools/README.md).
- [Scanner du dépôt](../../scripts/ai-tools/inventory/scan_repository.py).
- Tests du scanner dans `scripts/ai-tools/tests/`.

## Conditions de démarrage d'un développement fonctionnel

Avant d'ouvrir un chantier applicatif important :
- l'inventaire du dépôt doit pouvoir être produit ;
- les consignes et le contexte de tâche doivent être identifiables ;
- les commandes de contrôle disponibles doivent être documentées ;
- les sorties et erreurs doivent être distinguées ;
- le périmètre local et les données à préserver doivent être connus.

Une exception peut être décidée pour une correction urgente ou un travail exploratoire clairement isolé.

## Gouvernance

- Ce chantier est transversal : il n'est pas un nouveau jalon fonctionnel et ne décale pas J0 à J13.
- Chaque outil livré doit avoir une documentation, une commande d'exécution, des exemples et des tests adaptés.
- Un outil expérimental est étiqueté comme tel ; il ne devient pas une dépendance obligatoire avant validation.
- Aucun résultat n'est annoncé comme vérifié s'il n'a pas été exécuté dans l'environnement indiqué.
