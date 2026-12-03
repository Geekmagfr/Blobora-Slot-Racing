# 02 — Interfaces mécaniques G2

## 1. Principe

Les interfaces définissent les références et les conditions de montage. Les adaptateurs assurent la compatibilité avec les composants physiques.

Le Core ne doit pas intégrer directement une géométrie propriétaire lorsqu'une pièce d'adaptation démontable peut assurer la liaison.

## 2. Interfaces prévues

| ID | Interface | Fonction | État |
|---|---|---|---|
| INT-01 | Front axle | Support de l'axe avant | À dimensionner |
| INT-02 | Rear axle | Support de l'axe arrière | À dimensionner |
| INT-03 | Motor pod | Montage du moteur | Paramétrique |
| INT-04 | Transmission | Positionnement pignon/couronne | Profil à mesurer |
| INT-05 | Guide | Pivot et débattement du guide | À dimensionner |
| INT-06 | Electrical contacts | Passage et maintien des contacts | À dimensionner |
| INT-07 | Wheels | Compatibilité roues / axes / voies | Paramétrique |

## 3. Axes et paliers

Référence de départ : axe de diamètre 2.38 mm. Cette valeur est une hypothèse de conception à confirmer sur les composants choisis.

Paramètres :
- `AXLE_DIAMETER`
- `BEARING_OUTER_DIAMETER`
- `BEARING_WIDTH`
- `BEARING_SEAT_CLEARANCE`
- `AXIAL_ENDPLAY`
- `AXLE_RETENTION_TYPE`

Les supports arrière doivent être renforcés et reliés au module arrière rigide. Les inserts ou bagues du commerce sont préférables à un simple alésage imprimé lorsque la précision et la durabilité sont nécessaires.

Le diamètre d'alésage imprimé ne doit pas être figé avant calibration de l'imprimante et essai de montage.

## 4. Berceau moteur

Le berceau moteur est une pièce séparée et remplaçable. Il se fixe au module arrière et ne doit pas être porté par les flexures centrales.

Paramètres :
- `MOTOR_TYPE`
- `MOTOR_LENGTH`
- `MOTOR_BODY_WIDTH`
- `MOTOR_BODY_HEIGHT`
- `MOTOR_SHAFT_DIAMETER`
- `MOTOR_SHAFT_OFFSET`
- `MOTOR_AXIS_X`
- `MOTOR_AXIS_Z`
- `MOTOR_ADJUSTMENT_X`
- `MOTOR_ADJUSTMENT_Z`

Les familles FC130, Carrera E200 et FF-050 ne sont pas présumées interchangeables. Chaque support doit provenir d'un profil dimensionnel propre.

La fixation à deux vis avec surfaces de référence et détrompeur est une proposition de conception, à valider en CAO.

## 5. Transmission

Le pignon et la couronne doivent être décrits par un profil d'engrenage complet. Le nombre de dents seul ne définit pas la compatibilité.

Paramètres à documenter :
- nombre de dents ;
- module ou géométrie équivalente ;
- angle de pression si applicable ;
- largeur de denture ;
- diamètre primitif ou diamètre de référence ;
- entraxe nominal ;
- jeu fonctionnel ;
- type de fixation sur arbre.

La valeur de 27 dents pour la couronne est uniquement une piste de configuration initiale, pas une spécification universelle.

## 6. Guide et contacts

Le pivot du guide est référencé à l'origine du Core (X = 0, Y = 0). La hauteur, le jeu vertical, le débattement et les butées restent paramétrables.

Le support doit permettre :
- rotation libre dans la plage définie ;
- débattement vertical contrôlé ;
- remplacement du guide ;
- passage des deux contacts électriques ;
- séparation physique des deux polarités.

Les dimensions doivent être établies à partir du guide et des tresses retenus.

## 7. Roues

Paramètres :
- `FRONT_WHEEL_DIAMETER`
- `REAR_WHEEL_DIAMETER`
- `FRONT_WHEEL_WIDTH`
- `REAR_WHEEL_WIDTH`
- `WHEEL_BORE_DIAMETER`
- `WHEEL_HUB_LENGTH`
- `WHEEL_OFFSET`

La hauteur d'axe est calculée à partir du rayon de roulement retenu. La voie est mesurée entre plans médians des roues, et non entre leurs faces extérieures.

## 8. Tolérances et impression

Les valeurs de jeu doivent être configurables par procédé, matériau et imprimante.

Paramètres de compensation :
- `PRINT_XY_COMPENSATION`
- `PRINT_Z_COMPENSATION`
- `HOLE_COMPENSATION`
- `FIT_CLEARANCE`

Une valeur d'alésage de 2.41 mm pour un axe nominal de 2.38 mm peut servir de premier coupon d'essai FDM, mais ne constitue pas une tolérance garantie.

Les ajustements glissants et serrés doivent être calibrés avec des éprouvettes dédiées. Les inserts métalliques peuvent être privilégiés pour les zones d'usure.

## 9. Profils de composants

Les profils doivent être indépendants de la géométrie du Core et conserver leur provenance :

- fabricant et référence commerciale, si connus ;
- dimensions mesurées ;
- méthode et date de mesure ;
- tolérances ou incertitudes ;
- source documentaire ;
- statut : hypothèse, mesuré, vérifié en montage ou validé en piste.

Ne pas renseigner une dimension supposée comme une mesure réelle.
