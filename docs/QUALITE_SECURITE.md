# Qualité, conformité et sécurité

Ces exigences guident chaque PR et seront adaptées aux conventions constatées du portail.

## Qualité
- Une PR correspond à une évolution vérifiable; éviter les refontes opportunistes.
- Suivre les conventions, formats et versions prises en charge par Blobora Portal.
- Garder explicites les frontières domaine / interface / catalogue / intégration.
- Documenter les décisions structurantes, formats et migrations.
- Exécuter les vérifications ciblées prévues; rapporter commande et résultat, sans prétendre qu'un contrôle a passé s'il n'a pas tourné.
- Prévoir des contrôles pour permissions, compatibilité, transformations géométriques et erreurs de validation selon les changements.
- Examiner messages d'erreur, cas limites, accessibilité et usage mobile avant validation visuelle.

## Sécurité
- Réutiliser identité, sessions, contrôles CSRF, validation et journalisation du portail.
- Vérifier l'autorisation côté serveur pour chaque action sensible.
- Isoler données selon organisation et partage explicite.
- Valider les fichiers importés, limites de taille, type réel et contenu; ne jamais exécuter des fichiers.
- Encoder les sorties, utiliser des requêtes paramétrées, protéger formulaires et secrets.
- Limiter les données personnelles et fixer leur conservation/suppression selon le portail.
- Vérifier dépendances et licences avant adoption; aucune ressource externe obligatoire sans raison documentée.
- Traiter modèles 3D, images et exports comme entrées non fiables.

## Exactitude du catalogue
Pour chaque attribut important, conserver source, méthode de mesure ou état d'incertitude. Distinguer :
- données commerciales (référence, nom, période, contenu de boîte);
- compatibilité physique et électrique;
- géométrie (empreinte, voie, angle, rayon, ports);
- disponibilité et validation pour le Builder.

Ne rendre une pièce sélectionnable pour un calcul exact que si les paramètres nécessaires sont établis. Les résultats dérivés précisent leur méthode et leurs limites.

## Critères de revue
Les critères du jalon sont démontrés; les droits sont corrects; aucune régression connue du portail/catalogue; traductions et états vide/erreur couverts; contrôles pertinents passés ou échecs expliqués; docs et site n'annoncent pas plus que livré.

## Problèmes sensibles
Les vulnérabilités suivent les consignes de sécurité du dépôt Portal. Ne pas publier de secrets ni de détails exploitables dans une issue. Vérifier les consignes au lieu d'inventer une procédure.
