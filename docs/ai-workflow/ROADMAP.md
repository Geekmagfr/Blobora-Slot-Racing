# Workflow IA & outillage local — priorité transversale

**Identifiant : INFRA-AI**  
**Nature : chantier transversal prioritaire, hors numérotation J0–J13.**

Ce chantier précède les développements fonctionnels des domaines. Il ne modifie pas les identifiants existants et ne valide aucun jalon applicatif.

## Objectif

Construire un environnement de développement reproductible dans lequel Claude (ou un autre agent) se concentre sur la conception, l'implémentation et l'analyse, tandis que les outils locaux exécutent les opérations déterministes, répétitives ou volumineuses.

La réduction des tokens doit venir d'une meilleure sélection et synthèse du contexte, jamais de la suppression du raisonnement, des tests, de la documentation ou de la revue.

## Principes d'architecture

1. **Agent IA = concepteur et développeur** : comprend le besoin, définit les contrats, écrit le code et interprète les résultats.
2. **Outils locaux = atelier d'exécution** : inventorient, génèrent, testent, mesurent et contrôlent de manière reproductible.
3. **Git = source de vérité** : seuls les artefacts utiles, maintenables et reproductibles sont versionnés.
4. **Rapports = interface compacte** : les outils produisent un résumé lisible par l'agent et conservent les détails localement.
5. **Humain = décisionnaire** : valide le périmètre, les choix structurants, les preuves physiques et les jalons.

## Priorité et phases

| Phase | Priorité | Livrable | Critère de sortie |
|---|---|---|---|
| A0 | Immédiate | Règles agents, architecture documentaire, inventaire local | Contexte de départ court et reproductible |
| A1 | Haute | Socle CLI, rapports JSON/Markdown, validation des liens et documents | Commandes locales documentées et testées |
| A2 | Haute | Outils catalogue, références Carrera et cohérence des données | Anomalies détectées sans modifier les sources |
| A3 | Haute | Outillage CAO/maillage FreeCAD/STL | Génération et contrôles numériques reproductibles |
| A4 | Moyenne | Tests, simulateurs, rapports ciblés par domaine | Résultats exploitables sans charger les logs complets |
| A5 | Moyenne | CI GitHub Actions et contrôles de PR | Contrôles automatiques cohérents avec les commandes locales |

Les phases A0 et A1 sont le premier objectif de réalisation. Les phases A2 et A3 sont préparées ensuite, sans présumer des outils effectivement installés.

## Livrables attendus

- [Règles agents](../../AGENTS.md) et consignes Claude cohérentes.
- [Spécification des outils locaux](LOCAL_TOOLING.md).
- [Guide des scripts](../../scripts/ai-tools/README.md).
- Inventaire de dépôt et rapports compacts.
- Validateurs de Markdown, liens, roadmaps, données catalogue et références.
- Génération et contrôle géométrique des modèles CAO.
- Tests ciblés, synthèse des résultats et preuves.
- Intégration CI après stabilisation des commandes locales.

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
