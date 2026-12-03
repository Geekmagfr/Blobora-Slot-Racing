# 03 — Architecture structurelle G3

## 1. Architecture retenue pour le premier prototype

Le premier prototype est conçu autour d'une structure principale monobloc, avec des sous-ensembles démontables pour les composants qui nécessitent adaptation ou remplacement.

La structure comprend :
1. Front Module ;
2. Flex Module ;
3. Rear Module ;
4. Motor Pod interchangeable ;
5. Adaptateurs supérieurs et accessoires.

Cette architecture est une proposition pré-CAO. La géométrie exacte sera affinée après analyse des volumes réels des composants.

## 2. Front Module

Fonctions :
- maintenir l'alignement des paliers avant ;
- porter l'interface du guide ;
- réserver le passage des contacts électriques ;
- relier les deux côtés du châssis par une traverse.

La traverse avant est envisagée avec une épaisseur nominale initiale de 3 mm. Les bossages de palier, dimensions de logement et rayons seront définis après choix des bagues ou inserts.

## 3. Flex Module

Le module central doit autoriser une torsion contrôlée entre les modules avant et arrière, tout en conservant une liaison longitudinale.

Hypothèse initiale :
| Paramètre | Valeur de départ |
|---|---:|
| Longueur de flexion | 36 mm |
| Nombre de flexures | 2 |
| Largeur d'une flexure | 3 mm |
| Épaisseur d'une flexure | 1.2 mm |
| Position latérale indicative | Y = ±14 mm |
| Rayon de raccordement minimal initial | 2 mm |

Ces dimensions ne sont pas validées mécaniquement. Elles dépendent fortement du matériau, de l'orientation des couches, de la géométrie des raccordements et de la fatigue.

Les flexures doivent être modélisées sans angles rentrants vifs. La conception doit éviter que des fixations LEGO ou carrosserie ne court-circuitent la flexibilité recherchée.

## 4. Rear Module

Le module arrière doit être le plus rigide possible dans la zone de transmission.

Il comprend :
- traverse arrière ;
- supports gauche et droit de paliers ;
- dégagement de la couronne ;
- interface de fixation du berceau moteur ;
- éventuelles réservations de lest.

Les deux supports de paliers doivent être reliés structurellement. Le berceau moteur doit être fixé à ce même module afin de préserver l'entraxe de transmission.

## 5. Motor Pod

Le berceau moteur est une pièce séparée, remplaçable et spécifique à une famille de moteurs.

Proposition :
- fixation par deux vis ;
- surfaces de référence répétables ;
- détrompeur mécanique ;
- réglage d'entraxe par lumières oblongues si nécessaire ;
- démontage possible sans retirer l'axe arrière.

Le réglage ne sera défini qu'après sélection d'une transmission réelle.

## 6. Interfaces supérieures

L'interface LEGO est portée par un adaptateur amovible. Les tenons LEGO ne sont pas intégrés aux flexures ni aux longerons du Core.

L'adaptateur doit :
- respecter le pas nominal LEGO de 8 mm ;
- se fixer sur des points définis du Core ;
- permettre un réglage longitudinal si la conception le permet ;
- ne pas imposer de contrainte parasite au module flexible.

Des interfaces distinctes pourront être prévues pour carrosseries non LEGO et lest.

## 7. Matériaux et orientation d'impression

Matériaux à évaluer :
- PLA : prototype dimensionnel, pas de validation de flexion durable ;
- PETG : premier prototype roulant à tester ;
- ABS/ASA : option à évaluer selon équipement ;
- PA12/nylon : candidat pour une version flexible évoluée.

Orientation initiale proposée : châssis posé à plat, flexures imprimées dans le plan XY. Cette hypothèse doit être validée par éprouvettes, car l'adhésion inter-couches et le sens des efforts affectent la résistance.

## 8. Plan de validation

### Test A — Géométrie
- contrôler les positions et parallélismes des axes ;
- contrôler la symétrie ;
- vérifier le dégagement des roues ;
- vérifier le débattement du guide.

### Test B — Flexion
- mesurer la déformation sous sollicitation définie ;
- contrôler le retour élastique ;
- inspecter les raccordements ;
- répéter les cycles pour détecter fissures ou déformation permanente.

### Test C — Transmission
- contrôler l'entraxe et le jeu pignon/couronne ;
- vérifier l'absence de contact avec le châssis ;
- contrôler que la flexion centrale n'affecte pas le maillage.

### Test D — Impression
- calibrer les alésages et logements ;
- contrôler les inserts ;
- mesurer les dimensions critiques après impression.

## 9. Risques à traiter en G4

- La flexure de 1.2 mm peut être trop souple ou trop fragile selon le matériau.
- Les supports de paliers imprimés peuvent manquer de précision sans inserts.
- La position du moteur ne peut être figée sans connaître le moteur et la transmission.
- L'enveloppe 80 × 44 mm doit être confrontée aux volumes des composants réels.
- Les flexures latérales à Y = ±14 mm doivent être vérifiées avec les traverses et les supports de paliers.

## 10. Critère de sortie G3

G3 est suffisamment documenté pour démarrer la construction du modèle maître, mais pas pour lancer une impression définitive. G4 devra d'abord créer une CAO paramétrique, vérifier les volumes et générer des coupons d'essai pour les zones fonctionnelles.


## Addendum G4 — révision de l'écartement des flexures

La première implantation à Y = ±18 mm plaçait les longerons dans la zone des alésages transversaux des paliers. Pour éviter qu'un longeron ne traverse ou n'obstrue le passage de l'axe, le paramètre de position latérale est révisé à Y = ±14 mm dans le jeu de paramètres G4. Les bossages restent positionnés plus à l'extérieur et sont repris par les traverses. Cette correction est une évolution de conception issue de la revue d'encombrement ; elle doit être contrôlée dans FreeCAD avant toute fabrication.
