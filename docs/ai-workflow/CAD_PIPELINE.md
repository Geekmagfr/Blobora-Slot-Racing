# Pipeline CAO local — contrat A3

## Objectif

Faire de FreeCAD le moteur géométrique du projet, et des outils Python locaux l'orchestrateur, le contrôleur et le producteur de rapports. L'agent IA prépare les paramètres et interprète les résultats ; il ne prétend pas avoir exécuté FreeCAD lorsque l'exécution a lieu sur le poste de référence.

Le pipeline doit fonctionner sur Windows et macOS, avec compatibilité Linux recherchée. FreeCAD reste une application externe : il ne doit pas devenir une dépendance importable par le Python système.

## Chaîne cible

1. **Entrée** : fichier JSON de paramètres versionné, macro/script FreeCAD, version FreeCAD et options explicites.
2. **Prévalidation Python** : JSON lisible, structure minimale, unités déclarées, nombres finis, paramètres obligatoires présents, cohérence des références maîtres.
3. **Construction FreeCAD** : génération du document natif à partir des paramètres, sans dialogue dans le chemin automatisé.
4. **Contrôle BRep** : objets attendus, formes non nulles, validité topologique, nombre de solides, volumes et boîtes englobantes.
5. **Exports** : FCStd natif, STEP pour échange CAO, STL pour fabrication additive ; les sources natives et les paramètres restent les références.
6. **Contrôle des maillages** : fichier lisible, triangles, sommets, normales, dimensions, volume si calculable, défauts détectés et limites.
7. **Rapport** : JSON machine-readable et résumé Markdown, enregistrés sous `.local/cad-builds/`.
8. **Revue humaine** : lecture du rapport, inspection visuelle, comparaison avec mesures indépendantes, puis décision de prototypage.

## Contrat de sortie

Chaque exécution produit un dossier identifié par configuration et date/identifiant de build, sans écraser un build précédent par défaut :

```text
.local/cad-builds/<configuration>/<build-id>/
├── model.FCStd
├── exports/
│   ├── model.step
│   └── model.stl
├── report.json
└── report.md
```

Le rapport doit contenir au minimum :
- identifiant de configuration et empreinte du JSON source ;
- version FreeCAD et version du pipeline ;
- date, commit Git et options de génération ;
- statut distinct pour prévalidation, génération, BRep, exports et maillage ;
- objets attendus et observés ;
- solides, validité, volume, aire et bounding box lorsque disponibles ;
- fichiers produits, taille et empreinte ;
- erreurs, avertissements, contrôles non exécutés et limites.

Les chemins de sortie sont confinés à `.local/`. Aucune écriture dans les paramètres, scans ou sources CAO.

## Niveaux de preuve

| Niveau | Ce qui est établi | Ce qui ne l'est pas |
|---|---|---|
| Paramètres prévalidés | JSON et cohérence arithmétique | Géométrie construite |
| Génération exécutée | FreeCAD a produit un document | Validité géométrique |
| BRep contrôlé | Topologie et propriétés géométriques rapportées | Fabricabilité |
| Maillage contrôlé | Qualité numérique du STL examinée | Ajustement réel |
| Prototype imprimé | Pièce physique obtenue | Compatibilité fonctionnelle |
| Essai physique | Comportement observé selon protocole | Généralisation hors conditions testées |

Un solide BRep valide ou un STL fermé ne prouve ni la résistance mécanique, ni la qualité d'impression, ni l'ajustement sur une pièce Carrera/LEGO, ni la sécurité d'utilisation.

## Règles de conception du pipeline

- Séparer la construction géométrique de l'interface graphique.
- Toute entrée et sortie est explicite ; ne pas dépendre du répertoire courant.
- Ne pas modifier automatiquement les paramètres pour faire passer un contrôle.
- Ne pas inférer une cote manquante depuis un scan ou une gamme commerciale.
- Les valeurs `unknown`, `approximate`, `incomplete` restent visibles dans les rapports.
- Ne pas confondre hypothèse de présentation, cote nominale et mesure physique.
- Exporter uniquement les objets explicitement marqués comme exportables ; exclure les enveloppes de visualisation si elles ne sont pas destinées à la fabrication.
- Les contrôles impossibles doivent être marqués « non exécutés », jamais « réussis ».
- Les résultats géométriques sont déterministes à version FreeCAD, paramètres et options identiques, hors métadonnées variables.

## Portabilité

Le lanceur Python doit accepter un chemin explicite vers l'exécutable FreeCAD (option ou variable d'environnement), détecter les installations courantes sans supposer un chemin unique, puis afficher la commande exacte utilisée. Si FreeCAD est absent ou si le mode console n'est pas disponible, la commande doit échouer proprement et proposer le lancement manuel documenté.

La compatibilité de chaque version et plateforme doit être consignée à partir d'une exécution réelle. Ne pas annoncer Windows/macOS/Linux comme validés sur la seule base du code.

## Première cible

Le premier modèle cible est le Core Generic 1:32 existant. La macro G4 actuelle est un prototype graphique avec des hypothèses géométriques ; A3 doit la rendre automatisable sans changer ses paramètres métier ni augmenter artificiellement son niveau de maturité.

La génération de pièces de piste sera raccordée au même contrat après validation de cette première chaîne.
