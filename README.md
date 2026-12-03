# Blobora Slot Racing

**Blobora Slot Racing** (abrégé **Blobora SR**) est un projet de module web pour [Blobora Portal](https://github.com/Geekmagfr/Blobora-Portal). Son objectif est d'aider les particuliers et les associations à gérer leur matériel de slot racing et à concevoir des circuits réalistes.

> Le dépôt contient déjà un catalogue Carrera travaillé, avec des sources documentées et des références confirmées. Ce catalogue est une base à préserver; il ne constitue pas encore une application de gestion ou un éditeur prêt à l'emploi.

## Cap initial

- Intégrer le module au portail Blobora, avec une entrée dédiée dans le menu latéral.
- Gérer un stock de rails, voitures, pièces, alimentation et accessoires.
- Concevoir des circuits en 2D à partir de pièces physiques compatibles.
- Démarrer avec les rails de la plateforme Carrera 1:24, notamment les circuits Carrera DIGITAL 132 (voitures à l'échelle 1:32). La plateforme de rails Carrera concernée est physiquement à l'échelle 1:24 : ne pas confondre échelle des rails et échelle des voitures.
- Fournir une interface traduisible, en français par défaut.
- Respecter les rôles et permissions du portail.

Les vues 3D, l'import de décors, la génération locale de circuits, la simulation et les fonctions d'impression 3D sont planifiées ou différées selon [la feuille de route](ROADMAP.md). Elles ne doivent pas être présentées comme déjà disponibles.

## Documents de référence

| Fichier | Objet |
|---|---|
| [Cahier des charges](docs/CAHIER_DES_CHARGES.md) | Besoins, périmètre, règles de comportement et critères d'acceptation |
| [Jalons](docs/JALONS.md) | Découpage en livraisons petites et vérifiables |
| [Feuille de route](ROADMAP.md) | Ordre et état des travaux |
| [Architecture cible](docs/ARCHITECTURE_CIBLE.md) | Principes d'intégration et limites techniques |
| [Qualité et sécurité](docs/QUALITE_SECURITE.md) | Garde-fous et critères de revue |
| [Claude](CLAUDE.md) | Instructions de réalisation et de versionnement |
| [ChatGPT](CHATGPT.md) | Revue transversale et entretien du mini-site |
| [Fonctions différées](docs/FONCTIONS_DIFFEREES.md) | Idées à évaluer avant toute intégration |
| [Changelog](CHANGELOG.md) | Changements associés aux jalons validés |
| [Mini-site](site/index.html) | Présentation statique du projet, tenue à jour au fil des jalons |

## Règles de réalisation

1. Lire les consignes applicables avant chaque tâche.
2. Examiner le code et les contrats du portail avant de décider d'une architecture d'intégration.
3. Livrer un changement fonctionnel à la fois, dans une petite PR explicite.
4. Appuyer les mesures, compatibilités et capacités annoncées sur des sources vérifiables.
5. Conserver les données existantes et distinguer les faits, hypothèses et inconnues.
6. Ne déclarer un jalon terminé qu'après revue humaine et validation des critères associés.

## État du projet

Le catalogue Carrera est en cours de consolidation. Le premier jalon applicatif vise l'apparition de l'entrée du module dans le portail. Consulter [la feuille de route](ROADMAP.md) et [le mini-site](site/index.html) pour connaître l'état réellement livré.

## Licence

À confirmer à partir des métadonnées et fichiers de licence déjà présents dans le dépôt. Ne pas ajouter de licence ou de dépendance sous licence incompatible sans décision du propriétaire.
