# Scripts locaux — AI Tools

Outils déterministes destinés à réduire les opérations répétitives et le bruit dans le contexte des agents IA.

## État

Le socle est en cours de construction. Les outils réellement disponibles sont listés ci-dessous ; une fonctionnalité simplement prévue ne doit pas être présentée comme implémentée.

## Outils disponibles

| Domaine | Outil | Usage |
|---|---|---|
| Inventaire | `inventory/scan_repository.py` | Inventaire compact et reproductible des fichiers du dépôt |

## Exécution

Depuis la racine du dépôt :

```bash
python3 scripts/ai-tools/inventory/scan_repository.py
```

Pour écrire le rapport JSON dans le répertoire local ignoré par Git :

```bash
python3 scripts/ai-tools/inventory/scan_repository.py --output .local/reports/repository-inventory.json
```

Le script est en lecture seule sur le dépôt ; seul le chemin explicitement donné à `--output` est écrit.

## Conventions

- Python standard library en priorité.
- Compatible avec Python 3 disponible sur Debian 12.
- Pas de dépendance réseau.
- Lecture seule par défaut.
- Sortie courte et exploitable par un agent ; détails structurés à la demande.
- Codes de retour documentés.
- Aucun rapport temporaire ou cache dans Git.

Voir [le contrat des outils locaux](../../docs/ai-workflow/LOCAL_TOOLING.md) et [la roadmap INFRA-AI](../../docs/ai-workflow/ROADMAP.md).
