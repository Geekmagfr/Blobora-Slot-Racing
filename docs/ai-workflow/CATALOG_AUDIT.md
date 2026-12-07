# Audit local du catalogue Carrera (A2)

## Installation

La commande A2 utilise PyYAML. Installer cette dépendance séparément du générateur du Project Hub :

```bash
python3 -m pip install -r requirements-ai-tools.txt
```

## Commande

Depuis la racine du dépôt :

```bash
# Résumé court
python3 scripts/ai-tools/cli.py catalog-audit

# Rapport JSON
python3 scripts/ai-tools/cli.py --format json catalog-audit

# Rapport détaillé conservé localement
python3 scripts/ai-tools/cli.py --output .local/reports/catalog-audit.json catalog-audit

# Limiter le contrôle à un sous-répertoire du catalogue
python3 scripts/ai-tools/cli.py catalog-audit --path shared/track-catalog/systems/carrera
```

Les rapports suivent le contrat commun : sortie courte par défaut, JSON/Markdown sur demande, code 0 sans erreur, 1 si des erreurs de données sont détectées, 2 en cas d'erreur d'utilisation ou d'exécution. Les rapports écrits restent confinés à `.local/`.

## Contrôles effectués

- Lecture des fichiers YAML avec `yaml.safe_load`, sans exécution de tags Python.
- Détection des erreurs de syntaxe et des documents vides.
- Détection des identifiants `source_id` dupliqués et des `piece_id` dupliqués dans un même fichier.
- Vérification des références `source_ids` contre les sources déclarées dans le catalogue.
- Contrôle de cohérence élémentaire des dimensions en millimètres et des angles.
- Signalement des valeurs `geometry_status` hors vocabulaire connu.

## Limites et règles de prudence

- L'outil est en lecture seule et ne corrige jamais les données.
- Il ne vérifie pas les URL, ne télécharge aucune source et n'utilise aucun réseau.
- Il ne déduit aucune dimension et ne juge pas les données inconnues comme erronées.
- Les états `unknown`, `approximate` et `incomplete` sont valides.
- Une référence commerciale n'est pas assimilée à une géométrie.
- La distinction plateforme physique / gamme commerciale ou électronique / produit est conservée.
- Les doublons commerciaux entre fichiers ou les ressemblances de noms ne déclenchent pas de fusion automatique.
- L'application complète des JSON Schema et les contrôles métier avancés restent des évolutions distinctes.

## Tests

```bash
python3 -m unittest discover -s scripts/ai-tools/tests -v
```
