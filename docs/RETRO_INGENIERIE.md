# Rétro-ingénierie et métrologie

Cette page définit la méthode commune de Blobora Slot Racing pour relever des composants physiques, en reconstruire une géométrie CAO exploitable et produire des pièces compatibles avec le matériel réel.

Le périmètre couvre notamment les rails et accessoires Carrera, les châssis de voitures, les supports moteur, les guides, les transmissions, les fixations et les pièces de remplacement.

> **Principe directeur :** le scan 3D documente la forme ; les instruments de métrologie établissent les dimensions fonctionnelles ; la CAO paramétrique constitue la définition technique modifiable. Aucun maillage issu d'un scanner ne doit être considéré seul comme une pièce mécaniquement validée.

## 1. Objectifs

- Conserver une référence numérique fidèle des composants d'origine.
- Relever les dimensions fonctionnelles et les tolérances d'assemblage.
- Reconstruire des modèles CAO paramétriques et modifiables.
- Adapter, réparer ou améliorer des composants sans perdre la compatibilité avec les interfaces existantes.
- Comparer les prototypes imprimés aux références physiques.
- Documenter la provenance, les hypothèses, les mesures et les essais de chaque pièce.

## 2. Chaîne de rétro-ingénierie

| Étape | Opération | Outils et livrables |
|---|---|---|
| 1. Identifier | Identifier la pièce, sa référence, son fabricant, son échelle et son rôle mécanique. Photographier avant démontage. | Fiche de pièce, photos, identifiant unique. |
| 2. Préparer | Nettoyer sans dégrader, démonter si nécessaire, repérer les surfaces de référence et les zones fonctionnelles. | Éclairage, support stable, marqueurs de scan si requis. |
| 3. Numériser | Capturer les surfaces accessibles sous plusieurs angles et contrôler la couverture. | Scanner 3D, logiciel d'acquisition, maillage brut. |
| 4. Mesurer | Relever séparément les dimensions critiques : diamètres, épaisseurs, entraxes, profondeurs, jeux et interfaces. | Pied à coulisse, micromètre, jauges, moyens de contrôle des entraxes. |
| 5. Traiter | Aligner les captures, fusionner, nettoyer et vérifier l'échelle du maillage. Conserver une copie brute intacte. | Logiciel du scanner, MeshLab ou CloudCompare ; PLY/OBJ/STL selon le besoin. |
| 6. Reconstruire | Recréer les formes fonctionnelles et les références géométriques dans une CAO paramétrique. Ne pas convertir aveuglément chaque triangle en surface CAO. | FreeCAD ; modèle natif paramétrique et export STEP. |
| 7. Contrôler | Comparer le modèle aux mesures indépendantes, vérifier les interfaces, les jeux, les symétries, les collisions et les tolérances. | Mesures consignées, contrôles CAO, comparaison maillage/CAO. |
| 8. Fabriquer | Générer un maillage d'impression, imprimer une éprouvette ou un prototype et contrôler la pièce obtenue. | Slicer, imprimante 3D, STL/3MF, instruments de mesure. |
| 9. Valider | Réaliser les essais d'assemblage et de fonctionnement sur les composants réels. Corriger et versionner. | Banc ou montage d'essai, photos, rapport d'essai. |

### Statuts à distinguer

- **Numérisé** : un scan exploitable est conservé.
- **Mesuré** : les cotes critiques sont relevées et leur méthode est documentée.
- **Reconstruit** : un modèle CAO paramétrique existe.
- **Contrôlé numériquement** : géométrie, dimensions et interfaces ont été vérifiées dans les limites des outils utilisés.
- **Prototype imprimé** : une pièce physique a été fabriquée.
- **Essayé physiquement** : l'ajustement et le fonctionnement ont été testés sur le matériel réel.
- **Validé** : les critères d'acceptation sont satisfaits et la validation humaine est consignée.

Ces statuts ne sont pas interchangeables. Un fichier STL exporté ne prouve ni la précision dimensionnelle, ni la compatibilité mécanique.

## 3. Équipement de numérisation 3D

### Scanner 3D

Le besoin prioritaire porte sur des objets de taille moyenne, principalement des pièces de 10 à 300 mm : châssis, carrosseries, supports, accessoires et éléments de piste.

Critères de sélection :
- bonne capture des géométries complexes et des surfaces courbes ;
- volume de capture adapté aux pièces de 10 à 300 mm ;
- suivi stable et possibilité de reprendre plusieurs vues ;
- export des maillages dans des formats ouverts (PLY, OBJ ou STL) ;
- fonctionnement réellement pris en charge sous Windows et macOS, selon les ordinateurs disponibles ;
- logiciel d'acquisition utilisable sans abonnement obligatoire ;
- disponibilité des accessoires, mises à jour et documentation.

**Candidat à évaluer dans le budget initial inférieur à 500 € : Revopoint INSPIRE 2.** Il constitue une piste de présélection, pas une décision d'achat définitive. Avant commande, vérifier sur les pages fabricant à jour : prix livré en France, compatibilité exacte avec chaque ordinateur, configuration minimale, taille minimale de pièce, modes de capture, formats exportés et conditions logicielles. Effectuer si possible un essai sur une pièce noire, une surface brillante et un composant comportant des trous ou des logements.

Un scanner à lumière structurée ou laser infrarouge peut faciliter la capture de surfaces difficiles, mais la technologie seule ne garantit pas la précision. Les valeurs annoncées par les fabricants ne remplacent pas un contrôle métrologique sur la pièce réelle.

### Préparation et accessoires de scan

- Plateau tournant manuel ou motorisé : facilite les captures régulières d'une pièce immobile.
- Trépied ou support stable : limite les mouvements et améliore la répétabilité.
- Marqueurs de suivi : aident le logiciel à recaler les vues lorsque la géométrie manque de repères.
- Spray matifiant adapté à la numérisation : à réserver aux surfaces trop réfléchissantes ou transparentes, après vérification de sa compatibilité avec la pièce ; éviter tout dépôt sur les surfaces fonctionnelles.
- Éclairage diffus : réduit les ombres lors des photographies de référence.

Le scan doit rester non destructif autant que possible. Les pièces doivent être photographiées avant toute préparation de surface.

## 4. Instruments de métrologie complémentaires

Le scanner restitue une enveloppe géométrique ; les instruments de mesure contrôlent les dimensions qui conditionnent l'assemblage et le fonctionnement. Ils sont complémentaires et non substituables.

| Instrument | Utilité principale | Précautions et critères |
|---|---|---|
| Pied à coulisse numérique de qualité | Mesures extérieures, intérieures, épaisseurs, profondeurs courantes et entraxes accessibles. Outil polyvalent pour les pièces moyennes. | Choisir un modèle robuste, avec certificat ou spécification d'exactitude documentée, résolution adaptée (souvent 0,01 mm) et capacité suffisante. La résolution affichée n'est pas l'exactitude garantie. |
| Micromètre extérieur | Mesurer avec répétabilité les petits diamètres, axes, épaisseurs et pièces cylindriques. | Préférer un modèle 0–25 mm pour commencer, avec cliquet ou limiteur de friction. Vérifier le zéro et utiliser une force de mesure constante. |
| Micromètre intérieur ou alésomètre | Contrôler précisément les alésages lorsque le pied à coulisse ne suffit pas. | À acquérir selon les besoins réels et les diamètres rencontrés. |
| Jauges de diamètre / piges étalons | Contrôler un diamètre de trou ou d'axe, comparer des alésages et caractériser un ajustement. | Un jeu de piges calibrées est préférable à une simple estimation au pied à coulisse pour les petits alésages. |
| Jauge de profondeur | Mesurer la profondeur d'un logement, d'un lamage, d'une rainure ou d'un épaulement. | Utiliser une base d'appui stable ; contrôler que la tige ne touche pas une pente ou un fond irrégulier. |
| Jauges télescopiques d'alésage | Relever des diamètres intérieurs difficiles d'accès, puis mesurer la jauge au micromètre. | Demande de la pratique ; la mesure dépend de la bonne mise en place. |
| Cales étalons | Vérifier ou régler certains instruments et établir des références dimensionnelles. | Choisir une classe adaptée à l'objectif et conserver propres les faces de mesure. |
| Jauges d'épaisseur | Mesurer les jeux, espacements et écarts entre deux surfaces. | Utiles pour les jeux mécaniques, contacts et contrôles d'assemblage. |

### Contrôle des entraxes

Les entraxes sont déterminants pour les fixations, supports moteur, essieux, axes, trous de vis et interfaces entre pièces.

Moyens recommandés :
- Pied à coulisse pour les entraxes accessibles, en mesurant les bords des trous et en tenant compte de leurs diamètres.
- Piges étalons introduites dans les trous pour matérialiser leurs centres et améliorer le relevé.
- Marbre ou plaque de référence, équerre et trusquin / jauge de hauteur pour reporter des positions depuis un même plan de référence.
- Gabarit de perçage ou gabarit de contrôle imprimé, uniquement après validation de ses propres dimensions.
- Comparateur et support pour contrôler un alignement, un faux-rond ou une répétabilité de position.
- Pour les géométries complexes ou les exigences élevées : mesure optique ou machine de mesure tridimensionnelle, à externaliser si nécessaire.

Toujours préciser la convention de mesure : centre-à-centre, bord-à-bord ou axe-à-axe. Ne jamais enregistrer un entraxe sans indiquer la méthode et les références utilisées.

### Équipement d'atelier complémentaire

- Marbre ou plaque de référence plane : établir une base de mesure stable.
- Équerre de mécanicien : contrôler perpendicularité et équerrage.
- Comparateur à cadran avec support : contrôler faux-rond, déplacement et répétabilité.
- Loupe ou microscope numérique : inspecter les petits détails, bavures, usures et défauts.
- Jeu de cales et jauges de rayons : caractériser jeux et profils simples.

L'acquisition de l'ensemble peut être progressive. Priorité initiale : pied à coulisse de qualité, micromètre extérieur, jeu de piges de diamètre et moyen fiable de mesurer les profondeurs et entraxes. Compléter selon les composants réellement étudiés.

## 5. Logiciels et formats

| Outil | Fonction dans la chaîne | Formats / remarques |
|---|---|---|
| Logiciel du scanner (ex. Revo Scan) | Acquisition, suivi, alignement initial, fusion et export du scan. | Conserver le projet natif si le logiciel le permet, ainsi qu'un export ouvert. |
| MeshLab | Nettoyage, inspection, simplification et réparation de maillages. | PLY, OBJ, STL et autres formats pris en charge. |
| CloudCompare | Inspection, alignement et comparaison de nuages de points ou maillages ; utile pour mesurer des écarts. | Outil complémentaire pour les contrôles de déviation. |
| FreeCAD | Reconstruction de la géométrie mécanique en CAO paramétrique, contraintes, interfaces et mises en plan. | Source CAO native ; STEP pour l'échange de solides ; STL/3MF pour la fabrication. |
| Slicer d'impression 3D | Préparer l'impression, orientation, supports et paramètres de fabrication. | 3MF de projet et G-code généré localement. |

Les outils proposés sont privilégiés pour leur disponibilité et leur interopérabilité. Vérifier les versions et compatibilités des logiciels avec Windows et macOS avant de figer l'environnement.

### Règle de conservation des données

Pour chaque pièce, conserver séparément :
1. **Référence originale** : photos, référence fabricant, état et provenance.
2. **Acquisition brute** : projet du scanner et scan non modifié.
3. **Maillage traité** : version nettoyée, sans écraser le brut.
4. **Mesures** : tableau de cotes, instruments, méthode, date, opérateur et incertitudes connues.
5. **CAO paramétrique** : fichier natif faisant autorité pour la conception.
6. **Exports de fabrication** : STL/3MF générés depuis la CAO.
7. **Contrôles et essais** : comparaison, résultats, photos et décisions.

Le fichier STEP est un format d'échange ; il ne remplace pas le fichier CAO natif paramétrique. Les maillages et exports sont des dérivés, jamais la seule source de vérité lorsqu'une CAO paramétrique existe.

## 6. Procédure de contrôle dimensionnel

Pour chaque pièce reconstruite :
- établir les références fonctionnelles (plans, axes, surfaces d'appui) ;
- distinguer les cotes nominales, les cotes mesurées et les hypothèses ;
- associer chaque cote critique à un instrument et à une méthode ;
- noter la résolution et, si connue, l'exactitude de l'instrument ;
- effectuer plusieurs mesures lorsque la répétabilité est importante ;
- comparer les cotes fonctionnelles indépendamment du maillage ;
- définir les tolérances en fonction de l'usage, du matériau et du procédé d'impression ;
- contrôler le prototype imprimé, pas seulement le modèle numérique.

Ne pas appliquer une tolérance générique à toutes les pièces. Les ajustements doivent être déterminés par fonction : glissant, serré, démontable, libre ou structurel. Les jeux d'impression dépendent notamment de la machine, du matériau, de l'orientation et du procédé.

## 7. Cas d'usage prioritaires Blobora Slot Racing

| Famille | Exemples | Points critiques |
|---|---|---|
| Châssis et voitures | Core Chassis, supports moteur, berceaux, supports d'essieux, adaptateurs de carrosserie | Empattement, voies, alignement des axes, hauteur de garde au sol, logement du moteur, fixation de carrosserie. |
| Rails et pièces de piste | Raccords, supports, transitions, loopings, renforts et accessoires Carrera | Profil de rail, largeur, hauteur, entraxes, continuité de surface, verrouillage et compatibilité d'échelle. |
| Transmission | Pignons, couronnes, axes et supports | Diamètres, module et nombre de dents, alésages, coaxialité, jeu et alignement. Pour les dentures, privilégier une reconstruction géométrique paramétrique plutôt qu'une simple copie du maillage. |
| Accessoires | Fixations, clips, supports et gabarits | Géométrie d'accroche, élasticité, épaisseur, orientation d'impression et résistance. |

Les pièces de référence Carrera doivent être identifiées par gamme et échelle. Ne pas extrapoler une compatibilité entre 1:43, 1:32 et 1:24 sans relevés et essais spécifiques.

## 8. Fiche de relevé par pièce

Chaque étude doit au minimum consigner :

- Identifiant unique et nom de la pièce.
- Famille du projet et sous-système.
- Fabricant, référence, gamme et échelle si connus.
- Source et conditions d'obtention de la pièce.
- Photos avant numérisation et état d'usure.
- Scanner, logiciel, version, paramètres et date de capture.
- Instruments de mesure et caractéristiques utiles.
- Références géométriques et tableau des cotes.
- Hypothèses, dimensions reconstruites et tolérances visées.
- Liens vers scan brut, maillage traité, CAO native et exports.
- Résultats de contrôles numériques, prototype et essais physiques.
- Décisions, anomalies connues et historique des révisions.

## 9. Principes de qualité et de traçabilité

- Ne jamais écraser le scan brut.
- Ne jamais présenter une cote estimée comme une mesure.
- Ne jamais déduire une tolérance de la seule résolution du scanner.
- Ne pas reconstruire une pièce mécanique en conservant aveuglément les défauts de son maillage.
- Garder les références et interfaces fonctionnelles explicites dans la CAO.
- Sourcer les données fabricant et distinguer celles-ci des mesures réalisées.
- Ne pas publier de pièce comme compatible ou validée sans essai physique correspondant.
- Respecter les licences, droits et conditions de réutilisation des modèles et données d'origine.

## 10. Mise en œuvre progressive

| Priorité | Action | Résultat attendu |
|---|---|---|
| P0 | Définir la fiche de relevé, les conventions de mesure et l'arborescence des données. | Études reproductibles et traçables. |
| P1 | Constituer le socle métrologique : pied à coulisse, micromètre, piges, jauge de profondeur et moyens de contrôle des entraxes. | Cotes fonctionnelles vérifiables. |
| P2 | Évaluer puis acquérir un scanner adapté aux pièces moyennes et aux ordinateurs disponibles. | Captures 3D exploitables et archivables. |
| P3 | Mettre en place les outils logiciels et la procédure de reconstruction FreeCAD. | Chaîne scan-vers-CAO maîtrisée. |
| P4 | Réaliser une étude pilote sur un châssis, un élément de rail et une pièce mécanique. | Procédure éprouvée sur trois cas représentatifs. |
| P5 | Généraliser la bibliothèque de références et les contrôles de prototypes. | Réutilisation des données entre les sous-projets. |

**Critère de réussite de l'étude pilote :** une pièce physique identifiée, des scans bruts archivés, des mesures indépendantes documentées, une CAO paramétrique reconstruite, un prototype contrôlé et un compte rendu d'essai. Tant que ces preuves ne sont pas réunies, l'étude reste en cours.

---
Cette documentation décrit une méthode cible. Elle ne signifie pas que le scanner, les instruments ou les procédures ont déjà été achetés, installés ou validés.
