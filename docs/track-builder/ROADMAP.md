# Roadmap — Builder de circuits

Le Builder exploite le catalogue partagé. Les vues 2D/3D dérivent d'un même modèle ; le rendu n'est jamais la source de vérité.

| Composant | Livrable | État |
|---|---|---|
| Modèle circuit | Topologie, pièces, transformations, unités | À concevoir |
| Validateur | Connexions, orientation, fermeture, erreurs | À concevoir |
| Éditeur 2D | Placement, rotation, sélection, sauvegarde | À réaliser |
| Bilan matériel | Liste des pièces et dimensions | Dépend du catalogue |
| Ergonomie tactile | Gestes, zoom, clavier, accessibilité | À réaliser |
| Vue 3D | Visualisation dérivée | À étudier |
| Relief/décor | Élévation, espace réel, imports | Différé |
| Import/export | Formats et conversions | À étudier |
| Générateur local | Génération déterministe et stock | Différé |

Jalons : J4 catalogue ; J5 première conception 2D ; J6 stock/partage ; J7 ergonomie ; J8 3D ; J9 relief ; J10 interopérabilité ; J11 génération. Une pièce incomplète ne produit pas de fermeture exacte. Signaler les inconnues, ne jamais corriger silencieusement les dimensions. Imports non fiables : contrôler formats, licences et unités.
