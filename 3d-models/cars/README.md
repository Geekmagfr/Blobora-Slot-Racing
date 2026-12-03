# Blobora Slot Racing — 3D Models

Ce dossier regroupe la conception mécanique, les spécifications paramétriques et les futurs fichiers CAO du châssis universel destiné aux voitures LEGO de slot racing.

L'objectif est de concevoir un **Core Chassis indépendant des fabricants**, auquel pourront être raccordés des modules et adaptateurs pour différents moteurs, trains roulants, guides, transmissions et carrosseries.

## Auteur et attribution

**Auteur original : Eric Fourchon**, à l'origine des projets Blobora publiés depuis [Geekmag.fr](https://Geekmag.fr).

Le Core Chassis présenté dans ce dossier est une conception originale du projet Blobora Slot Racing. Toute redistribution des fichiers de conception et tout produit fabriqué à partir de ceux-ci doivent conserver les mentions d'attribution et de licence applicables. Les adaptations redistribuées doivent également signaler les modifications apportées, avec leur date et une brève description, conformément à la licence.

## Licence

Les fichiers de conception matérielle contenus dans ce dossier sont publiés sous **CERN Open Hardware Licence Version 2 – Permissive (`CERN-OHL-P-2.0`)**. Voir le fichier [LICENSE](LICENSE) pour le texte intégral. Cette licence couvre le contenu de `3d-models/` uniquement ; elle ne détermine pas la licence du reste du dépôt.

## État du projet

| Étape | Sujet | État |
|---|---|---|
| G0 | Principes et repère mécanique | Défini |
| G1 | Paramètres maîtres et architecture CAO | Défini |
| G2 | Interfaces mécaniques | Spécification initiale |
| G3 | Structure physique du châssis | Architecture proposée |
| G4 | Premier modèle CAO paramétrique | Générateur FreeCAD ajouté ; exécution à vérifier |
| G5 | Prototypes imprimés et essais | À réaliser |

Les dimensions G0 à G3 sont des **valeurs nominales de conception**, pas des cotes certifiées ni des dimensions Carrera garanties. Les paramètres qui dépendent de composants réels devront être mesurés avant de figer les interfaces.

## Organisation

```text
3d-models/
├── README.md
├── docs/
│   ├── 00-coordinate-system.md
│   ├── 01-core-chassis-specification.md
│   ├── 02-mechanical-interfaces.md
│   └── 03-structure-g3.md
├── parameters/
│   └── core-generic-132.json
├── cad/
│   ├── freecad/
│   │   ├── README.md
│   │   └── Build_Core_Generic_132.FCMacro
│   └── exports/
│       ├── step/
│       └── stl/
├── profiles/
│   ├── motors/
│   ├── axles/
│   ├── transmissions/
│   ├── guides/
│   ├── wheels/
│   └── configurations/
└── tests/
    ├── dimensional/
    ├── fit/
    └── flex/
```

Le générateur FreeCAD G4 est disponible dans `cad/freecad/`. Le document `.FCStd` est généré localement à l'exécution de la macro ; il n'est pas encore commité. Les profils de composants seront ajoutés après relevé dimensionnel ou sélection documentée de composants.

## Principes de conception

1. Le Core définit la géométrie structurelle et les références mécaniques communes.
2. Les interfaces sont stables et indépendantes des marques.
3. Les composants spécifiques sont intégrés au moyen d'adaptateurs remplaçables.
4. La carrosserie et les tenons LEGO ne doivent pas imposer la géométrie du châssis mécanique.
5. Les paramètres dérivés doivent être calculés à partir d'un jeu de paramètres maîtres.
6. Toute cote non mesurée doit être identifiée comme hypothèse ou valeur de prototype.
7. Les modèles CAO, paramètres, profils et exports doivent rester traçables entre eux.

## Unités et conventions

- Unité de longueur : millimètre (mm).
- Angles : degrés, sauf indication contraire.
- Repère : voir [Système de coordonnées](docs/00-coordinate-system.md).
- Les noms de paramètres sont en anglais, en majuscules avec underscores.
- La documentation explicative est rédigée en français.

## Démarrage

Lire dans l'ordre :

1. [Système de coordonnées et références](docs/00-coordinate-system.md)
2. [Spécification du Core Chassis](docs/01-core-chassis-specification.md)
3. [Interfaces mécaniques](docs/02-mechanical-interfaces.md)
4. [Architecture structurelle G3](docs/03-structure-g3.md)
5. [Premier modèle FreeCAD G4](docs/04-g4-freecad-model.md)

## Statut de maturité

Ce dossier décrit une conception en phase de prototype CAO. Le générateur G4 doit encore être exécuté et contrôlé dans FreeCAD ; aucun modèle imprimable n'est validé. Ne pas utiliser les valeurs provisoires comme spécifications de fabrication sans vérification, impression d'éprouvettes et essais mécaniques.
