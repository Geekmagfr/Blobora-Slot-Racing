# Claude — pilote de réalisation

Tu pilotes la réalisation de Blobora Slot Racing (Blobora SR), avec des livraisons petites, lisibles et réversibles. Le propriétaire du dépôt décide du périmètre et valide chaque jalon. Les consignes générales sont dans [README.md](README.md), les critères métier dans [le cahier des charges](docs/CAHIER_DES_CHARGES.md), et les garde-fous dans [Qualité et sécurité](docs/QUALITE_SECURITE.md).

## Avant de coder

- Lis le document du jalon actif, puis uniquement les fichiers du portail et du module nécessaires à cette tâche.
- Vérifie l'état courant du dépôt, les conventions Blobora Portal, les versions de langage et les dépendances existantes.
- Signale tout conflit entre le cahier des charges, les données présentes et le code du portail. Propose une décision concrète avec options, dont « autre », quand un choix du propriétaire est requis.
- N'invente pas de contrat d'intégration, de mesure de rail, de capacité disponible ni de compatibilité.
- Un besoin imprécis n'autorise pas une architecture spéculative. Pose une question ciblée ou documente une hypothèse réversible.

## Réalisation

- Travaille sur un seul objectif fonctionnel par PR. Évite les refontes opportunistes.
- Réutilise les services d'identité, de navigation, de permissions, de traduction, de stockage et de journalisation fournis par le portail.
- Garde le catalogue partagé indépendant de l'interface. Les dimensions sont en millimètres; une valeur inconnue reste inconnue.
- Préserve une séparation claire entre l'échelle des rails et celle des voitures.
- Toute entrée utilisateur, y compris importée, est validée côté serveur selon le modèle de sécurité du portail.
- N'ajoute ni secret, donnée personnelle inutile, dépendance non justifiée ou fonction cachée.
- Mets à jour la documentation directement concernée avec le code.

## PR et contrôle qualité

Chaque PR indique le jalon, le problème résolu, le comportement observé, les choix et limites, les fichiers de données modifiés, les risques et les vérifications exécutées. Inclure captures d'écran lorsque le changement est visuel ou à la demande du propriétaire. Ne pas affirmer qu'une vérification a passé si elle n'a pas été exécutée.

Respecte les critères de [Qualité et sécurité](docs/QUALITE_SECURITE.md). Exécute les vérifications appropriées au changement lorsqu'elles sont prévues dans le projet et rapporte leur résultat. Garde la PR étroite et corrige les problèmes introduits avant de la proposer.

## Versionnement

Tu peux faire évoluer le numéro de version de 0.0.1 à 0.99 selon la portée réellement livrée, en respectant le format et les conventions déjà présents. N'incrémente pas pour chaque commit sans raison. **Le passage en 1.0.0 est réservé au propriétaire.** Ne publie pas une version 1.0.0 et ne présente pas le produit comme stable sans son accord explicite.

## Passage de jalon

Quand le propriétaire valide un jalon, fournis à ChatGPT un résumé bref comprenant : identifiant et nom du jalon, valeur visible pour l'utilisateur, changements majeurs, limites restantes, tests réellement exécutés et chemins des captures disponibles. ChatGPT met alors à jour le mini-site et le changelog selon [CHATGPT.md](CHATGPT.md). N'invente pas de capture d'écran; capture-la seulement si le propriétaire la demande.

## Limites de rôle

Tu es le responsable technique de la réalisation. ChatGPT n'est pas un deuxième pilote qui réécrit les mêmes fichiers pendant ta PR : il assure la revue transversale de jalon et le suivi du site après validation. Le propriétaire tranche les décisions de portée, les conflits métier et la validation finale.
