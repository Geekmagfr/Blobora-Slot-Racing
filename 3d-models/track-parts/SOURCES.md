# Sources documentaires et géométriques — Carrera DIGITAL 132

Dernière analyse : 2026-12-03.

Ce dossier recense les sources utilisées pour reconstruire les interfaces et la géométrie des rails. Il distingue les documents du fabricant, les bases tierces, les bibliothèques de logiciels et les mesures physiques.

## Sources prioritaires

### S1 — Catalogue Carrera 2023 (document fabricant)

- URL : https://www.toy.cz/db/downloads/370_carrera_katalog_2023_original.pdf
- Pages utiles : 88–89 du PDF (rayons, références de pièces et accessoires).
- Données relevées : rayons R1 à R4 annoncés à 0,4 / 0,6 / 0,8 / 1,0 m ; références des courbes et angles ; références des lignes droites.
- Nature : document de catalogue Carrera, hébergé par un distributeur tiers.
- Confiance : élevée pour les références et valeurs explicitement imprimées ; la convention exacte du rayon doit être interprétée avec S2.
- Note importante : le catalogue indique que les rails DIGITAL 132 sont à l'échelle 1:24 alors que les voitures sont à l'échelle 1:32 (page 3 du PDF). Ne pas confondre échelle des voitures et échelle du rail.

### S2 — Carrera Slots, tableau de mesures de rails

- URL : https://www.carreraslots.com/cp_carrera_help.html
- Section : « Carrera Track Measurements ».
- Données relevées : largeur nominale du rail 200 mm, largeur réelle annoncée 198 mm ; largeur nominale du bas-côté 100 mm, réelle annoncée 99 mm ; longueurs des droites ; rayons des bords intérieur et extérieur pour les courbes.
- Nature : documentation d'un revendeur spécialisé, non fabricant.
- Confiance : moyenne à élevée comme source secondaire ; à confronter à une mesure physique.
- Utilisation : clarification de la convention des rayons et recoupement des longueurs.

### S3 — Catalogue Carrera 2020

- URL : https://www.slotcar-union.com/img/cms/gallery/catalogues/Anciens/CARRERA%20Catalog%202020.pdf
- Page utile : 90 (accessoires, rayons, références, angles et lignes droites).
- Nature : catalogue fabricant archivé sur un site tiers.
- Utilisation : recoupement historique des références et nomenclatures.
- Confiance : élevée pour ce qui est explicitement publié ; vérifier les éventuelles évolutions de références depuis 2020.

## Sources de bibliothèques logicielles et bases de données

### S4 — Ultimate Racer 3.0 (UR30)

- Site : https://www.uracerweb.org/
- Guide de format : https://www.phantomdrum.co.uk/scalexracer/circuits/ur/sxr-user-guide.pdf
- Passage utile : section « Editing Track Pieces », pages 16–17 du guide.
- Informations confirmées : les bibliothèques sont des fichiers texte ; les entrées utilisent notamment Shape et Lane1/Lane2. Shape décrit l'encombrement de la pièce et LaneN la position des voies dans l'exemple documenté.
- Confiance : élevée pour la structure du format illustré ; la sémantique complète de chaque champ et les unités doivent être confirmées sur une bibliothèque Carrera réelle.
- Statut d'extraction : format analysé ; bibliothèque Carrera DIGITAL 132 ancienne repérée, fichier original non encore importé dans ce dépôt.

### S5 — Bibliothèque Carrera DIGITAL 132 pour Ultimate Racer, Freeslotter (2009)

- URL : https://www.freeslotter.de/index.php?postID=442471&thread%2F43164-streckenplaner-ultimate-racer-neue-carrera-bahnteile%2F=
- Auteur du message : membre SmartImport ; publication du 29 octobre 2009.
- Fichiers signalés dans le fil : « CARRERA D132.txt » et « carrera d132_pitstop.txt » (le second à renommer en .inc pour UR30).
- Une version révisée est signalée dans un message du 27 décembre 2009.
- Limites signalées par l'auteur : certains éléments de bordure de changement de voie et pit stop ne s'assemblent pas simplement ; l'auteur indique ne pas avoir entièrement décodé tous les champs.
- Confiance : utile comme source communautaire historique, pas comme vérité mécanique.
- Statut : fichiers attachés repérés dans le fil, mais non téléchargés/inspectés dans cette analyse. Ne pas recopier dans le dépôt sans vérifier les conditions de réutilisation et la provenance.

### S6 — Carrera-Datenbank ADi (version 1.2, janvier 2018)

- URL : https://www.dienstac.de/adi/fl_07F.php
- Base Access gratuite, annoncée avec 114 produits de rails et accessoires Carrera DIGITAL 132, en plus des véhicules.
- La page propose une version complète (environ 630 Mo), une version allégée (environ 130 Mo), des compléments d'images et un lot de notices/catalogues PDF.
- Confiance : bonne piste de catalogage et d'identification des produits ; les dimensions doivent être extraites des notices/catalogues joints ou mesurées.
- Limites : base ancienne (état janvier 2018), environnement Access 32 bits annoncé ; vérifier la disponibilité et les conditions de réutilisation.

### S7 — Autorennbahnplaner

- URL : https://autorennbahnplaner.de/en/
- Référencé dans la page d'aide de Carrera Slots comme logiciel de planification de pistes Carrera.
- Statut : source candidate à examiner ; aucune donnée géométrique brute extraite à ce stade.
- Ne pas attribuer de précision dimensionnelle sans inspection des données exportées ou du logiciel.

### S8 — Trackwright

- URL : https://trackwright.com/
- Le site annonce un planificateur Carrera DIGITAL 124/132 avec 52 types de pièces, 281 produits et un visualiseur 3D.
- Statut : catalogue en ligne observé ; aucune extraction de ses données internes effectuée.
- Utilisation envisagée : recoupement de la nomenclature et visualisation des pièces, sous réserve des conditions d'utilisation du service.

### S9 — Article de Geekmag

- URL : https://geekmag.fr/blog/2023/01/24/les-meilleurs-logiciels-pour-dessiner-un-circuit-de-slot-racing/
- Source de découverte des logiciels de conception de circuits.
- Nature : article de veille, non source dimensionnelle primaire.

## Règles d'utilisation

1. Ne jamais confondre une dimension d'encombrement de logiciel avec une cote mécanique réelle.
2. Enregistrer séparément les valeurs constructeur, les valeurs de sources tierces, les valeurs calculées et les mesures physiques.
3. Ne pas importer une bibliothèque tierce complète sans vérifier sa licence et les droits de redistribution.
4. Conserver les liens, le titre, la date/édition, la page ou section, la méthode d'extraction et les incertitudes.
5. Les valeurs d'interface (rainure, contacts, connecteurs, ergots) restent inconnues tant qu'elles n'ont pas été mesurées ou documentées.
