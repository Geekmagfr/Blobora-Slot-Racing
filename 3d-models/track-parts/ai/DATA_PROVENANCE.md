# Provenance des données

Chaque cote fonctionnelle porte un statut et une source.

- `measured` : mesurée sur pièce ; outil, méthode, date et incertitude requis.
- `manufacturer` : publiée par fabricant ; document/URL et page/section requis.
- `calculated` : dérivée d'entrées identifiées ; formule requise.
- `assumed` : hypothèse provisoire ; justification et vérification prévues.
- `unknown` : aucune valeur fiable.

Exemple :
```yaml
id: carrera132.slot.width
value: null
unit: mm
status: unknown
source: null
method: null
date: null
uncertainty_mm: null
```
Ne pas qualifier de cote constructeur une valeur provenant d'un forum ou d'un modèle tiers.
