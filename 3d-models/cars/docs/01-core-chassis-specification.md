# 01 — Spécification du Core Chassis

## 1. Objectif

Le Core Chassis est une plateforme mécanique paramétrique pour voitures de slot racing à l'échelle 1:32, notamment destinées à recevoir des carrosseries LEGO.

Il ne doit pas reproduire le châssis propriétaire d'un fabricant. Il définit une structure et des interfaces mécaniques génériques. Les compatibilités Carrera DIGITAL 132, autres fabricants ou composants personnalisés seront réalisées par profils et adaptateurs documentés.

## 2. Architecture logique

```text
CORE CHASSIS
├── DATUMS
├── STRUCTURE
│   ├── FRONT MODULE
│   ├── FLEX MODULE
│   └── REAR MODULE
├── MOTOR POD INTERFACE
└── ADAPTER INTERFACES
    ├── GUIDE
    ├── AXLES / BEARINGS
    ├── ELECTRICAL
    ├── LEGO
    ├── BODY
    └── BALLAST
```

Le Core porte les références mécaniques communes. Les pièces spécifiques (berceau moteur, inserts de paliers, support de guide, adaptateur LEGO et adaptateur carrosserie) sont séparées autant que possible.

## 3. Paramètres maîtres initiaux

| Paramètre | Valeur | Statut |
|---|---:|---|
| `WHEELBASE` | 72.0 mm | Nominal |
| `FRONT_AXLE_X` | +36.0 mm | Dérivé / nominal |
| `REAR_AXLE_X` | -36.0 mm | Dérivé / nominal |
| `FRONT_TRACK` | 54.0 mm | Nominal |
| `REAR_TRACK` | 56.0 mm | Nominal |
| `CORE_WIDTH` | 44.0 mm | Enveloppe nominale |
| `CORE_LENGTH` | 80.0 mm | Enveloppe nominale |
| `AXLE_DIAMETER_REFERENCE` | 2.38 mm | Référence à confirmer |
| `BASE_THICKNESS` | 2.5 mm | Hypothèse G1 |
| `STUD_PITCH` | 8.0 mm | Interface LEGO nominale |

Les valeurs d'axes doivent être cohérentes avec l'empattement : `FRONT_AXLE_X = +WHEELBASE/2` et `REAR_AXLE_X = -WHEELBASE/2`, tant que le modèle reste symétrique longitudinalement.

## 4. Philosophie structurelle

- Module avant : maintient la géométrie de l'axe avant et du guide.
- Module central : assure la liaison et autorise une flexion contrôlée.
- Module arrière : supporte rigidement le train arrière et le berceau moteur.
- Berceau moteur : pièce interchangeable, fixée au module arrière.
- Interfaces supérieures : adaptateurs démontables pour LEGO et carrosseries.

La transmission doit rester principalement solidaire du module arrière afin que la flexion centrale ne modifie pas excessivement l'entraxe pignon/couronne.

## 5. Variantes futures

Les variantes ne doivent pas dupliquer la conception complète. Elles doivent modifier des paramètres ou sélectionner des profils :

- `CORE-GENERIC-132` : configuration de référence.
- `CORE-RIGID` : version avec liaison centrale plus rigide.
- `CORE-FLEX` : version avec flexibilité centrale ajustée.
- `CORE-CUSTOM` : composants et dimensions définis par l'utilisateur.

## 6. Règles de validation

Le générateur CAO devra au minimum vérifier :

- empattement positif et positions d'axes cohérentes ;
- symétrie des supports gauche/droite ;
- voie compatible avec l'enveloppe des supports ;
- dégagement des roues et pneus ;
- absence de collision entre couronne, pignon, moteur et structure ;
- débattement du guide sans collision ;
- passage des contacts électriques ;
- épaisseurs minimales configurées pour le procédé d'impression.

Une configuration non valide doit produire des erreurs explicites et bloquer l'export de fabrication.

## 7. Limites actuelles

Aucun moteur, pignon, couronne, guide ou palier n'est encore figé par mesure. Les dimensions de ces composants doivent être relevées sur des pièces physiques ou documentées par une source technique fiable avant de finaliser les interfaces.
