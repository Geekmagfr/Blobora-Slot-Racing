# 04 — G4 : premier modèle FreeCAD paramétrique

## Objectif

G4 introduit le premier générateur CAO du Core Generic 1:32. Le modèle est généré par une macro FreeCAD Python à partir du fichier de paramètres JSON :

- Macro : `cad/freecad/Build_Core_Generic_132.FCMacro`
- Paramètres : `parameters/core-generic-132.json`
- Document généré : `cad/freecad/core-generic-132-G4.FCStd`

La macro reconstruit les géométries à partir du JSON à chaque exécution. Le document FreeCAD contient également une feuille `Parameters` qui récapitule les valeurs chargées et leur niveau de maturité.

## Génération

1. Cloner le dépôt.
2. Ouvrir FreeCAD.
3. Exécuter `Build_Core_Generic_132.FCMacro` depuis le menu Macro.
4. Si le fichier JSON n'est pas trouvé automatiquement, sélectionner `3d-models/parameters/core-generic-132.json`.
5. Le document est enregistré à côté de la macro sous `core-generic-132-G4.FCStd`.

Pour modifier la géométrie, éditer le JSON, puis relancer la macro. La macro reconstruit le document nommé `CORE_GENERIC_132`. Les autres documents FreeCAD ouverts ne sont pas modifiés.

## Objets générés

| Objet | Contenu | Maturité |
|---|---|---|
| Front Module | Traverse avant, prolongements rigides et enveloppes de bossages de palier | Pré-CAO |
| Flex Module | Deux longerons longitudinaux symétriques | Prototype |
| Rear Module | Traverse arrière, prolongements rigides et enveloppes de bossages | Pré-CAO |
| Guide Pivot Envelope | Enveloppe indicative centrée sur l'origine | Hypothèse |
| Motor Pod Envelope | Volume de réservation visuel uniquement | Hypothèse |
| Removable LEGO Adapter | Plaque et tenons indicatifs, séparés du Core | Hypothèse |
| Parameters | Tableau des paramètres et statuts | Référence de génération |

## Hypothèses géométriques visibles

Les dimensions suivantes ne sont pas issues de relevés physiques et sont donc signalées comme provisoires dans le modèle :

- hauteur de référence de structure : 5 mm ;
- hauteur des longerons rigides : 3 mm ;
- diamètre extérieur des bossages de palier : 7 mm ;
- longueur des bossages : 5 mm ;
- alésage de démonstration : valeur `axle_bore_first_print_test` du JSON ;
- enveloppe de guide : diamètre extérieur 10 mm, diamètre intérieur 5 mm, hauteur 3 mm ;
- enveloppe moteur : 18 × 12 × 8 mm ;
- tenons LEGO de visualisation : diamètre 4,8 mm et hauteur 1,8 mm.

Ces formes servent à visualiser l'architecture et à préparer les vérifications d'encombrement. Elles ne constituent pas des spécifications de composants.

## Limites de cette première génération

- Le rayon de raccordement des flexures est enregistré mais les congés ne sont pas encore générés.
- Les paliers sont des bossages avec alésages de démonstration, pas des logements d'inserts validés.
- Le guide est une enveloppe, sans mécanisme de rotation ni débattement.
- Le berceau moteur n'est pas encore modélisé : son volume est uniquement indicatif.
- Le maillage pignon/couronne n'est pas généré, faute de profil d'engrenage mesuré.
- L'adaptateur LEGO est un aperçu géométrique, pas une pièce certifiée compatible.
- Aucun export STL/STEP automatique n'est réalisé à ce stade.

## Vérifications à effectuer dans FreeCAD

Après génération :

1. Vérifier que les trois modules structurels sont visibles et séparés.
2. Contrôler que les deux flexures sont symétriques.
3. Contrôler les positions X des axes avant et arrière.
4. Examiner les intersections et les raccordements entre modules.
5. Contrôler les enveloppes du guide, moteur et adaptateur LEGO.
6. Mesurer les volumes avec les composants physiques avant de figer les interfaces.

## Critères de sortie G4

G4 sera considéré comme validé lorsque :
- la macro s'exécute dans la version de FreeCAD retenue ;
- le document FCStd s'enregistre et se rouvre sans erreur ;
- les paramètres maîtres produisent les positions attendues ;
- les géométries sont des solides valides ;
- les collisions et discontinuités sont examinées ;
- un premier jeu de composants réels a été mesuré.

Le modèle actuel est un **prototype de construction paramétrique**, pas encore un châssis prêt à imprimer et à faire rouler.
