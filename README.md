# Blobora Slot Racing

**Blobora Slot Racing** (Blobora SR) est un projet modulaire pour [Blobora Portal](https://github.com/Geekmagfr/Blobora-Portal), consacré au slot racing : administration du matériel, conception de circuits, contrôle de piste et conception mécanique.

## Priorité transversale : workflow IA & outillage local

Le socle initial **A0 est réalisé** : règles communes pour les agents, documentation du workflow, inventaire local testé et rapports isolés dans `.local/`. La priorité suivante est A1 : CLI commune et validations documentaires.

Claude conçoit, code et analyse ; les outils locaux exécutent les inventaires, générations et contrôles répétitifs. La réduction des tokens passe par des contextes ciblés et des rapports compacts, jamais par une baisse de qualité ou de couverture.

- [Roadmap INFRA-AI](docs/ai-workflow/ROADMAP.md) — priorité et phases de réalisation.
- [Contrat des outils locaux](docs/ai-workflow/LOCAL_TOOLING.md) — sécurité, commandes et rapports.
- [Scripts locaux](scripts/ai-tools/README.md) — outils disponibles.
- [Règles communes des agents](AGENTS.md).

## Feuille de route fonctionnelle

- [Roadmap maître](ROADMAP.md) — progression consolidée, jalons et correspondance des identifiants.
- [Jalons](docs/JALONS.md) — critères de validation.
- [Architecture cible](docs/ARCHITECTURE_CIBLE.md) et [qualité/sécurité](docs/QUALITE_SECURITE.md).
- [Rétro-ingénierie et métrologie](docs/RETRO_INGENIERIE.md) — chaîne scan 3D, mesures, reconstruction CAO, contrôle et validation.

## Domaines

| Domaine | Documentation |
|---|---|
| Plateforme et intégration Portal | [docs/platform/ROADMAP.md](docs/platform/ROADMAP.md) |
| Contrôle de piste, Open Lap et PWA Blobora Race | [docs/race-control/ROADMAP.md](docs/race-control/ROADMAP.md) |
| Catalogue physique des rails | [docs/track-catalog/ROADMAP.md](docs/track-catalog/ROADMAP.md) |
| Builder 2D/3D | [docs/track-builder/ROADMAP.md](docs/track-builder/ROADMAP.md) |
| Châssis et voitures | [docs/car-chassis/ROADMAP.md](docs/car-chassis/ROADMAP.md) |
| Pièces de piste imprimables | [docs/track-parts/ROADMAP.md](docs/track-parts/ROADMAP.md) |
| Inventaire et associations | [docs/inventory/ROADMAP.md](docs/inventory/ROADMAP.md) |
| Simulation | [docs/simulator/ROADMAP.md](docs/simulator/ROADMAP.md) |
| Rétro-ingénierie transversale | [docs/RETRO_INGENIERIE.md](docs/RETRO_INGENIERIE.md) |

## Actifs existants à préserver

- [Catalogue partagé](shared/track-catalog/README.md), ses références et sources.
- [Modèles 3D](3d-models/README.md), CAO et paramètres.
- [Étude Open Lap](docs/INTEGRATION_OPENLAP.md).
- [Mini-site](site/index.html), sa [page rétro-ingénierie](site/retro-ingenierie.html) et le [changelog](CHANGELOG.md).

Le périmètre exhaustif actif du catalogue concerne la plateforme physique Carrera 1:24, utilisée par DIGITAL 124, DIGITAL 132 et EVOLUTION. Les voitures DIGITAL 132 sont à l'échelle 1:32 ; ne pas confondre échelle des rails et des voitures. Les autres familles/échelles sont différées.

## Règles

Lire les instructions racine et la roadmap du domaine avant chaque tâche. Examiner les contrats réels de Portal. Livrer un objectif vérifiable par PR. Sourcer mesures et compatibilités. Préserver catalogue, provenance, modèles 3D et historique. Distinguer documentation, CAO, contrôle numérique, prototype imprimé et essai physique. Un jalon n'est validé qu'après revue humaine et accord explicite du propriétaire.

## Documents IA

[Claude](CLAUDE.md) pilote la réalisation. [ChatGPT](CHATGPT.md) assure la revue transversale et le suivi du mini-site après validation. Les fonctions différées sont dans [docs/FONCTIONS_DIFFEREES.md](docs/FONCTIONS_DIFFEREES.md).

## Licence

Respecter les licences locales et celles des éventuels composants tiers. Ne pas ajouter de licence ou dépendance incompatible sans décision du propriétaire.


## Project Hub — vitrine et documentation

Le Project Hub devient la source éditoriale active : vitrine publique et documentation technique locale.

```bash
python3 -m pip install -r requirements-hub.txt
python3 scripts/hub.py
```

- Prévisualisation : `python3 scripts/hub.py`
- Validation : `python3 scripts/hub.py validate`
- Build public : `python3 scripts/hub.py build-public`

Les pages publiques sont dans `hub/public/`, les pages techniques dans `hub/internal/`. L'ancien site `site/` reste conservé en référence pendant la transition ; ne pas maintenir les contenus en parallèle.
