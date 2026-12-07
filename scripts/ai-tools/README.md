# Scripts locaux — AI Tools

Outils déterministes destinés à réduire les opérations répétitives et le bruit dans le contexte des agents IA.

## État A2

- Socle A0 : inventaire local, règles agents et confinement des rapports.
- Socle A1 : CLI commune, validation des liens Markdown, rapports JSON/Markdown.
- A2 : audit YAML du catalogue Carrera, identifiants, provenance, dimensions et angles.
- Lecture seule sur les sources ; aucun accès réseau.

## Installation des dépendances

```bash
python3 -m pip install -r requirements-ai-tools.txt
```

## CLI commune

Depuis la racine du dépôt :

```bash
python3 scripts/ai-tools/cli.py inventory
python3 scripts/ai-tools/cli.py --format json inventory
python3 scripts/ai-tools/cli.py validate-docs
python3 scripts/ai-tools/cli.py catalog-audit
python3 scripts/ai-tools/cli.py --format json catalog-audit
python3 scripts/ai-tools/cli.py --output .local/reports/catalog-audit.md catalog-audit
python3 scripts/ai-tools/cli.py catalog-audit --path shared/track-catalog/systems/carrera
python3 scripts/ai-tools/cli.py --help
```

Les options globales `--format` et `--output` précèdent la sous-commande. Les rapports écrits sont confinés à `.local/`.

## Audit catalogue

Le contrôle A2 lit les YAML via `yaml.safe_load`, contrôle la syntaxe, les identifiants locaux, les références de sources, les dimensions en mm et les angles. Il n'effectue aucune correction automatique et ne contacte aucune source externe.

Les statuts `unknown`, `approximate` et `incomplete` ne sont pas des erreurs. Une référence commerciale n'est pas une géométrie ; les doublons entre fichiers ne sont pas fusionnés automatiquement. L'application intégrale des JSON Schema est différée.

## Codes de retour

- 0 : contrôle exécuté sans erreur bloquante ;
- 1 : contrôle exécuté, erreurs détectées ;
- 2 : erreur d'utilisation ou d'exécution.

## Tests

```bash
python3 -m unittest discover -s scripts/ai-tools/tests -v
```

Voir `docs/ai-workflow/LOCAL_TOOLING.md` et `docs/ai-workflow/ROADMAP.md`.
