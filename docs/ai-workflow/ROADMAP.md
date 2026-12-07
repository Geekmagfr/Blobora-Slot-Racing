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
| A0 | Immédiate | Règles agents, architecture documentaire, inventaire local testé | Terminé |
| A1 | Haute | CLI commune, rapports JSON/Markdown, validation des liens Markdown internes | Implémenté |
| A2 | Haute | Audit YAML local du catalogue, cohérence des identifiants et références de sources | Implémenté dans cette PR ; exécution à confirmer dans l'environnement de référence |
| A3 | Haute | Outillage CAO/maillage FreeCAD/STL | En cours — contrat A3 cadré, implémentation A3.1 à réaliser |
| A4 | Moyenne | Tests, simulateurs, rapports ciblés par domaine | À réaliser |
| A5 | Moyenne | CI GitHub Actions et contrôles de PR | À réaliser |

A1 fournit le point d'entrée commun et un premier validateur documentaire. A2 ajoute un audit structurel prudent : il ne modifie pas les sources, ne consulte pas le réseau et ne transforme pas les inconnues en erreurs.

## A0 — critères de sortie

- Règles transversales documentées dans AGENTS.md.
- Consignes Claude et ChatGPT alignées sur les mêmes sources de vérité.
- Workflow et contrat de sécurité documentés dans docs/ai-workflow/.
- Répertoire .local/ exclu du versionnement.
- Premier outil d'inventaire local, sans dépendance tierce.
- Écriture des rapports limitée à .local/.
- Tests automatisés couvrant les cas nominaux et les erreurs.

## A1 — critères de sortie

- CLI commune avec sous-commandes explicites et aide intégrée.
- Commandes d'inventaire et de validation documentaire.
- Résumé court par défaut ; JSON et Markdown à la demande.
- Métadonnées de rapport : outil/version, date, commit si disponible, paramètres, compteurs et limites.
- Écriture des rapports strictement limitée à .local/.
- Validation des liens relatifs, cibles absentes et ancres Markdown/HTML.
- Liens externes ignorés, sans requête réseau.
- Tests automatisés couvrant cas valides, anomalies et garde-fous d'écriture.
- Documentation des commandes, limites et codes de retour.

## A2 — critères de sortie

- Lecture YAML sûre via PyYAML déclaré comme dépendance dédiée.
- Contrôle des fichiers YAML du catalogue et rapport exploitable par la CLI commune.
- Détection des erreurs de syntaxe, identifiants dupliqués dans un fichier, références de sources absentes, dimensions incohérentes et angles invalides.
- Les statuts unknown, approximate et incomplete restent acceptés.
- Aucune réécriture automatique, fusion de doublons, inférence de dimension ou requête réseau.
- Tests valides, invalides, historiques/ambigus et garde-fous de périmètre.
- Guide de commande, limites, codes de retour et exemples.
- Audit initial exécuté localement avant de déclarer A2 opérationnel.

## A3 — outillage CAO et maillage

Le contrat du pipeline est défini dans [CAD_PIPELINE.md](CAD_PIPELINE.md). Il sépare l'orchestration Python locale du moteur géométrique FreeCAD et impose des rapports explicites sur les contrôles réellement exécutés.

### A3.1 — génération et contrôle FreeCAD reproductibles

Issue de suivi : [#10](https://github.com/Geekmagfr/Blobora-Slot-Racing/issues/10).

- Première cible : Core Generic 1:32 et macro G4 existante.
- Sorties natives et exports STEP/STL dans `.local/cad-builds/`.
- Rapport JSON/Markdown : validité BRep, solides, bounding boxes, volumes, exports et limites.
- CLI Python sans dépendance FreeCAD dans l'interpréteur système.
- Tests Python indépendants du moteur et tests géométriques exécutés dans FreeCAD.
- Aucune validation mécanique déduite d'un contrôle numérique.

La phase reste non validée tant que les tests n'ont pas été exécutés dans l'environnement FreeCAD de référence.

## Livrables

- Règles agents : AGENTS.md.
- Contrat des outils : LOCAL_TOOLING.md.
- Guide et commandes : scripts/ai-tools/README.md.
- CLI : scripts/ai-tools/cli.py.
- Validateur documentaire : scripts/ai-tools/validation/validate_docs.py.
- Audit catalogue : scripts/ai-tools/catalog/audit_catalog.py.
- Tests : scripts/ai-tools/tests/.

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
