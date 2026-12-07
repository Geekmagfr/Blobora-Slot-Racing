# Scripts locaux — AI Tools

Outils déterministes destinés à réduire les opérations répétitives et le bruit dans le contexte des agents IA.

## État du socle A0

- Inventaire de dépôt disponible.
- Tests automatisés du scanner disponibles.
- Rapports JSON complets conservés dans `.local/`.
- Aucun accès réseau ni dépendance tierce.
- Aucun outil ne modifie les sources du dépôt.

## Outil disponible

| Domaine | Outil | Usage |
|---|---|---|
| Inventaire | `inventory/scan_repository.py` | Inventaire des fichiers présents, extensions et volumes |

## Exécution

Depuis la racine du dépôt :

```bash
python3 scripts/ai-tools/inventory/scan_repository.py
```

Écrire un rapport local :

```bash
python3 scripts/ai-tools/inventory/scan_repository.py \
  --output .local/reports/repository-inventory.json
```

Pour éviter toute écriture accidentelle dans les sources, `--output` n'accepte que des chemins situés sous `.local/`. Le répertoire est ignoré par Git.

## Tests

Python 3.10+ et bibliothèque standard uniquement :

```bash
python3 -m unittest discover -s scripts/ai-tools/tests -v
```

Les tests couvrent l'ordre déterministe, l'exclusion des répertoires générés, la production d'un rapport, le refus d'écrire hors de `.local/` et les erreurs de racine.

## Contrat commun

- Python standard library en priorité.
- Pas de dépendance réseau.
- Lecture seule sur les sources.
- Sortie JSON structurée ; détails temporaires sous `.local/`.
- Codes de retour : `0` succès, `2` erreur d'utilisation ou d'exécution.
- Aucun rapport temporaire ou cache dans Git.

Voir [le contrat des outils locaux](../../docs/ai-workflow/LOCAL_TOOLING.md) et [la roadmap INFRA-AI](../../docs/ai-workflow/ROADMAP.md).
