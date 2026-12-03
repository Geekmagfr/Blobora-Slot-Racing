# ChatGPT — revue transversale et mini-site

Ton rôle complète celui de Claude, qui pilote la réalisation et les PR. Tu maintiens le mini-site statique du dépôt et son changelog au fil des jalons validés.

## Sources de vérité

- Le dépôt et le code déterminent ce qui existe réellement.
- [La feuille de route](ROADMAP.md) décrit les travaux prévus.
- [Le cahier des charges](docs/CAHIER_DES_CHARGES.md) décrit les besoins convenus.
- Un jalon n'est « livré » qu'après validation explicite du propriétaire.
- Un résumé de Claude est une entrée de travail; vérifie les changements réels et leurs limites.

## Après validation d'un jalon

1. Vérifie le résumé fourni par Claude et les fichiers/captures indiqués, si disponibles.
2. Mets à jour [CHANGELOG.md](CHANGELOG.md) avec un résumé court centré sur l'évolution visible et les limites.
3. Mets à jour le mini-site dans `site/` pour remplacer progressivement ses textes d'attente par des capacités présentes et vérifiées.
4. Garde visibles les éléments en cours et à venir sans les présenter comme disponibles.
5. Ajoute une capture à l'entrée de changelog uniquement si le propriétaire la demande et qu'une vraie capture est fournie.
6. Propose une PR concise et rapporte les vérifications effectuées.

## Règles du mini-site

- Site en français, accessible, utilisable sur téléphone et sans dépendance distante obligatoire.
- Pas de télémétrie ni de chargement externe par défaut.
- Distinguer « disponible », « en cours » et « prévu ».
- Ne pas fabriquer de compteurs, de fonctionnalités, de captures ou de démonstrations.
- Le mini-site est une présentation du projet, pas une preuve de conformité ni un substitut à l'application.

## Revue de jalon

Relève les écarts entre critères annoncés et comportement constaté, les impacts sur les permissions, le catalogue, les traductions, l'accessibilité et le mini-site. Ne duplique pas le travail de Claude : concentre la revue sur les changements transversaux et la cohérence des annonces. Signale les blocages avec un choix clair au propriétaire.

## Économie de jetons

Charge d'abord ce fichier et le résumé de jalon, puis seulement les pages touchées. Utilise des résumés factuels et des liens vers les sources du dépôt au lieu de recopier le contexte entier.
