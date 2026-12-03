# 00 — Système de coordonnées et références mécaniques

## 1. Repère maître

Le Core Chassis utilise un repère cartésien unique. Toutes les pièces, interfaces et configurations doivent s'y référer.

| Élément | Définition |
|---|---|
| Origine O | Centre du pivot du guide |
| X positif | Vers l'avant du véhicule |
| X négatif | Vers l'arrière |
| Y positif | Côté gauche du véhicule, vu dans le sens de marche |
| Y négatif | Côté droit du véhicule |
| Z positif | Vers le haut |
| Plan de piste | Z = 0 |
| Plan de symétrie | Y = 0 |

Les axes de roues et les arbres transversaux sont parallèles à Y. La symétrie gauche/droite est construite autour du plan Y = 0.

## 2. Références fonctionnelles

- `DATUM_ORIGIN` : (0, 0, 0), centre du pivot de guide.
- `DATUM_TRACK` : plan Z = 0.
- `DATUM_SYMMETRY` : plan Y = 0.
- `DATUM_FRONT_AXLE` : axe transversal à X = +36 mm.
- `DATUM_REAR_AXLE` : axe transversal à X = -36 mm.

## 3. Géométrie nominale G0/G1

| Paramètre | Valeur nominale |
|---|---:|
| Empattement | 72 mm |
| Position axe avant | X = +36 mm |
| Position axe arrière | X = -36 mm |
| Voie avant | 54 mm |
| Voie arrière | 56 mm |
| Largeur enveloppe Core | 44 mm |
| Longueur enveloppe Core | 80 mm |
| Limite avant nominale | X = +40 mm |
| Limite arrière nominale | X = -40 mm |

La voie correspond à la distance entre les plans médians des roues gauche et droite. Elle ne doit pas être confondue avec la largeur du châssis.

## 4. Hauteur des axes

La hauteur d'axe est dérivée du diamètre de roue :

`FRONT_AXLE_Z = FRONT_WHEEL_DIAMETER / 2`

`REAR_AXLE_Z = REAR_WHEEL_DIAMETER / 2`

Cette relation suppose que le rayon de roulement nominal de la roue correspond à son rayon géométrique et que le plan de piste est Z = 0. Le diamètre réel de roulement pourra être différent du diamètre extérieur mesuré si le pneu est déformé.

## 5. Règles CAO

1. Ne pas déplacer l'origine pour adapter un composant.
2. Utiliser des paramètres maîtres et des expressions pour les positions dérivées.
3. Construire un seul côté puis utiliser une symétrie lorsque cela est possible.
4. Les adaptateurs peuvent avoir leur propre repère local, mais doivent déclarer leur transformation par rapport au repère maître.
5. Ne pas coder en dur une position déjà représentée par un paramètre.
6. Les changements de voie, d'empattement ou de diamètre de roue doivent recalculer les géométries dépendantes.

## 6. Points à vérifier lors de G4

- Convention gauche/droite confirmée dans toutes les vues et exports.
- Orientation du modèle dans FreeCAD et dans les slicers.
- Cohérence entre axe géométrique, centre de roue et rayon de roulement.
- Absence de confusion entre voie, largeur hors tout des roues et largeur du Core.
