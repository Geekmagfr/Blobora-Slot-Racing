# Architecture cible et principes d'intégration

Ce document exprime des principes, pas un contrat technique inventé. Le dépôt [Blobora Portal](https://github.com/Geekmagfr/Blobora-Portal) est la source de vérité pour ses interfaces et conventions. Claude doit l'inspecter avant d'implémenter.

## Limites logiques
1. **Intégration portail** : activation, navigation latérale, identité, organisation, permissions et localisation.
2. **Domaine Blobora SR** : inventaire, compatibilités et circuits, sans dupliquer identité ni membres.
3. **Catalogue partagé** : rails et références versionnés, traçables et indépendants du rendu.
4. **Éditeur** : transformations et validations déterministes; vues 2D/3D comme représentations du même modèle.
5. **Mini-site** : présentation statique indépendante de l'application.

## Contrats à découvrir avant codage
Vérifier et référencer : version minimum, structure d'un module, manifeste, point d'entrée, routage, menu, contrôle d'accès, portée multi-organisation, couche SQL, migrations, traduction, journalisation, composants Stock, règles de style, livraison et licence.

S'il n'existe pas de contrat documenté, proposer une décision d'architecture au propriétaire avec options et coût de maintenance. Éviter les couplages à des détails privés instables.

## Modèle de géométrie
- Unités internes explicites; longueurs de catalogue en millimètres.
- Séparer plateforme physique, gamme électronique et échelle des voitures.
- Distinguer référence commerciale et géométrie physique.
- Conserver l'état de validation, les sources et les géométries incomplètes.
- Refuser ou signaler les calculs qui exigent des ports, transformations, dimensions ou compatibilités inconnus.
- Ne jamais modifier silencieusement les dimensions pour fermer artificiellement un circuit.
- Les vues sont dérivées des données du domaine; elles ne sont pas la source de vérité.

## Sécurité et choix techniques
L'accès s'appuie sur les services du portail. Les données d'un espace ne sont pas lisibles d'un autre, les imports sont non fiables et les migrations restent réversibles autant que possible. Aucun moteur 3D, format d'échange, générateur ou simulateur n'est présélectionné. Pour chaque décision : besoin, options maintenues, compatibilité navigateur, licences, poids, accessibilité, performances et mode de secours. Consigner le choix avant de créer une dépendance structurante.
