# Catalogue partagé des rails de slot racing

Catalogue indépendant de l'interface et versionné dans le dépôt. Les descriptions commerciales et les géométries utilisables par un éditeur sont deux catégories distinctes.

## Périmètre actif
Le travail exhaustif porte sur la plateforme physique Carrera 1:24 qui sert à Carrera DIGITAL 124, DIGITAL 132 et EVOLUTION. DIGITAL 132 emploie des voitures à l'échelle 1:32 sur des rails de plateforme 1:24. Ne pas dupliquer la géométrie par gamme.

Les autres familles de rails et échelles sont différées. Un dossier ou une fiche de référence ne signifie pas que le catalogue est complet ni utilisable dans le Builder. Voir [ROADMAP.md](../../ROADMAP.md).

## Modèle conceptuel
1. **Plateforme physique** : dimensions, voies, rainures, trajectoires, connexions, rails et accessoires.
2. **Gamme commerciale/électronique** : DIGITAL 124, DIGITAL 132, EVOLUTION et caractéristiques de commande/compatibilité.
3. **Référence commerciale** : numéro d'article, nom, marché/année, quantité par emballage et état de commercialisation.

Une référence commerciale peut regrouper plusieurs éléments, et plusieurs références peuvent correspondre à une géométrie unique. Conserver ces relations sans dupliquer la forme des rails.

## Qualité et traçabilité
- Les dimensions géométriques sont en millimètres.
- Chaque donnée connue référence ses sources et son niveau d'évidence.
- `unknown` (inconnu) est préférable à une valeur inventée.
- Un rayon de catalogue ne définit pas les trajectoires des voies ni les transformations des connecteurs.
- Une pièce n'est pas utilisable pour placer exactement un circuit tant que son empreinte, ses trajectoires/voies, rainures et ports nécessaires ne sont pas établis.
- Les numéros d'article identifient un produit commercial, pas toujours une géométrie unique.
- Les données tierces ne sont pas redistribuées sans vérifier leur licence.
- Les divergences entre sources sont conservées et résolues explicitement.

Le registre existant constitue une base précieuse et évolutive. Le préserver pendant la construction de l'application.
