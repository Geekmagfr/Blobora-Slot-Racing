# Blobora Slot Racing — Modèles 3D

Ce répertoire regroupe les différentes familles de modèles 3D du projet. Chaque famille possède son propre sous-dossier, sa documentation, ses paramètres et, si nécessaire, sa licence.

La méthode transversale de [rétro-ingénierie et métrologie](../docs/RETRO_INGENIERIE.md) s'applique aux familles concernées : scans de référence, mesures indépendantes, reconstruction CAO paramétrique, contrôles et essais physiques. Les scans bruts ne remplacent pas les sources CAO natives.

## Familles de modèles

- [Cars — Châssis et pièces de voitures](cars/README.md) : conception du Core Chassis universel pour voitures LEGO de slot racing, fichiers FreeCAD, paramètres et documentation mécanique.
- [Track parts — Pièces de piste](track-parts/) : pièces et accessoires de piste imprimables.

## Organisation prévue

D'autres familles pourront être ajoutées sans mélanger leurs fichiers ni leurs licences, par exemple :

- `scenery/` — décor et accessoires de circuit ;
- `tools/` — gabarits et outils d'atelier.

Chaque sous-dossier pourra définir sa propre licence et ses propres règles d'attribution. La licence de `cars/` ne s'applique pas automatiquement aux autres familles ni au reste du dépôt.

## Traçabilité des pièces

Pour chaque étude de rétro-ingénierie, conserver distinctement :
- les photographies et informations de provenance ;
- le scan brut et le maillage traité ;
- le relevé dimensionnel et les instruments utilisés ;
- la CAO paramétrique native ;
- les exports de fabrication ;
- les rapports de contrôle, prototypes et essais.

Ne pas écraser les scans d'origine et ne pas annoncer une compatibilité sans validation correspondant au niveau de preuve revendiqué.
