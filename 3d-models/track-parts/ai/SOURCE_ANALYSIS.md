# Analyse des sources et plan d'extraction

## Résultat de la première passe (2026-12-03)

### Ce qui est déjà exploitable

- Le catalogue Carrera 2023 fournit les références et angles des rails standard et les rayons R1 à R4.
- Le tableau de Carrera Slots fournit une seconde lecture des rayons sous forme de rayons des bords intérieur/extérieur et donne des largeurs nominales/réelles.
- Le guide Ultimate Racer 3.0 décrit un format texte de bibliothèques. L'exemple montre Shape pour l'encombrement et Lane1/Lane2 pour les positions des voies.
- Une bibliothèque Carrera DIGITAL 132 communautaire pour UR30 est signalée sur Freeslotter (2009), avec une seconde version révisée. Les fichiers doivent encore être récupérés et inspectés.
- La base Access ADi recense 114 produits rails/accessoires en version janvier 2018 et pourrait aider à faire le lien entre références, photos, catalogues et notices.

### Alerte de terminologie importante

DIGITAL 132 désigne l'échelle des voitures, pas celle des rails. Le catalogue Carrera 2023 indique que les rails DIGITAL 132 sont à l'échelle 1:24. Toute documentation et tout modèle paramétrique doivent donc parler de « rails Carrera DIGITAL 132 » et ne pas supposer que la largeur physique du rail est à l'échelle 1:32.

### Interprétation des rayons

Le catalogue Carrera donne R1=400 mm, R2=600 mm, R3=800 mm et R4=1000 mm. Le tableau secondaire Carrera Slots précise pour les mêmes familles les rayons des bords intérieur/extérieur : R1 200/400 mm, R2 400/600 mm, R3 600/800 mm, R4 800/1000 mm.

Cette concordance suggère que le rayon publié dans le catalogue correspond au rayon du bord extérieur de la piste principale. C'est une interprétation recoupée, mais la définition de référence exacte doit être vérifiée sur une pièce physique avant de générer une géométrie finale. Ne pas assimiler ce rayon au rayon de la rainure ou à celui de la trajectoire des voitures.

### Limites actuelles

- La bibliothèque UR30 n'a pas encore été importée : les pièces jointes du forum sont seulement identifiées.
- Autorennbahnplaner et Trackwright sont des sources candidates ; aucune extraction de données internes n'a été effectuée.
- La base ADi est annoncée, mais non téléchargée ni analysée.
- Les cotes de rainure, contacts électriques, connecteurs, ergots et clips ne sont pas établies.
- Les cotes de la géométrie de looping Carrera 1:43 ne sont pas documentées dans cette passe.

## Prochaines tâches

1. Récupérer les fichiers joints UR30 sur Freeslotter et examiner leur structure et leurs références.
2. Comparer les pièces UR30 avec les références du catalogue 2023 et signaler les éléments absents ou obsolètes.
3. Examiner la base ADi et ses documents joints pour retrouver les notices des accessoires et rails.
4. Évaluer les possibilités d'export ou d'inspection d'Autorennbahnplaner et Trackwright sans contourner leurs protections.
5. Effectuer un relevé physique des interfaces Carrera : rainure, entraxe, contacts, connecteurs, clips et dimensions de raccord.
6. Ajouter les résultats extraits dans des fichiers normalisés, en conservant la provenance champ par champ.

## Règle de décision

Aucune pièce paramétrique ne doit être déclarée « compatible Carrera » sur la seule base d'un tracé 2D ou d'une boîte englobante de logiciel. La compatibilité dépend des interfaces physiques et électriques.
