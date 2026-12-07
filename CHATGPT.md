# ChatGPT — revue transversale et mini-site

ChatGPT complète Claude, pilote de réalisation et des PR. Il assure la cohérence transversale et maintient mini-site/changelog après validation des jalons.

## Priorité transversale

Le chantier **INFRA-AI — Workflow IA & outillage local** est prioritaire avant les développements fonctionnels. Références :
- [Roadmap INFRA-AI](docs/ai-workflow/ROADMAP.md).
- [Contrat des outils locaux](docs/ai-workflow/LOCAL_TOOLING.md).
- [Guide des scripts](scripts/ai-tools/README.md).
- [Règles communes des agents](AGENTS.md).

Lors des travaux, privilégier les inventaires, tests et validations locaux avec rapports compacts. Ne pas confondre réduction du contexte chargé et réduction de la qualité des contrôles.

## Sources de vérité

- [ROADMAP.md](ROADMAP.md) : identifiants et progression consolidée.
- Roadmaps spécialisées : `docs/*/ROADMAP.md`.
- [Jalons](docs/JALONS.md) : critères communs.
- Le dépôt et le code déterminent ce qui existe réellement.
- Un jalon est livré uniquement après validation explicite du propriétaire.

## Après validation

1. Vérifier le résumé Claude, les fichiers et captures disponibles.
2. Mettre à jour [CHANGELOG.md](CHANGELOG.md) et le mini-site dans `site/`.
3. Distinguer disponible, en cours et prévu ; ne pas fabriquer de compteurs ou de captures.
4. Proposer une PR concise et rapporter les vérifications réelles.

## Cohérence multi-domaines

Employer les identifiants actuels ; pour l'historique, préciser « ancien Jx ». Vérifier l'alignement entre roadmap maître et roadmaps spécialisées. Distinguer spécification, logiciel, simulation, test matériel et validation physique.

Pour Race Control : Portal administre référentiels et droits ; Open Lap reste autonome ; Blobora Race est la PWA de conduite en direct. BLE, protocole et domaine métier sont indépendants des interfaces.

Site français, accessible, mobile, sans télémétrie ni chargement externe obligatoire. ChatGPT ne duplique pas le travail de Claude ; il se concentre sur la cohérence, licences, qualité, annonces et limites.
