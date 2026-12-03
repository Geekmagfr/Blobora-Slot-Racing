# Cahier des charges — Blobora Slot Racing

## 1. Vision
Blobora Slot Racing (Blobora SR) est un module web pour Blobora Portal. Il aide un particulier ou une association à inventorier le matériel de slot racing, concevoir des circuits correspondant à des rails réellement compatibles et, à terme, visualiser et simuler leurs usages. Le module réutilise les identités, rôles, organisations et modules existants du portail.

## 2. Langue et terminologie
- Toute la documentation du dépôt est en français.
- L'interface est traduisible; le français est la langue initiale.
- Les chaînes d'interface suivent le mécanisme de traduction du portail.
- Nom du projet : **Blobora Slot Racing**, abréviation documentaire **Blobora SR**.
- Nom de l'éditeur : **Blobora Builder** est une proposition à confirmer; « Blobora Designer » ou un autre nom peut être choisi avant publication.
- La marque du portail s'écrit **Blobora**; le dépôt est nommé **Blobora-Slot-Racing**. Respecter ces graphies selon leur contexte.

## 3. Utilisateurs et permissions
Scénarios minimums :
- **Lecteur** : consulte stocks et circuits auxquels il a accès, sans les modifier.
- **Gestionnaire** : crée et met à jour les articles, stocks et circuits autorisés.
- **Administrateur** : configure l'activation du module et attribue les permissions selon les capacités du portail.

La matrice finale est à confirmer avec les rôles existants. Vérifier les droits côté serveur; masquer un bouton ne constitue pas un contrôle d'accès. Le partage respecte l'organisation et le périmètre de visibilité.

## 4. Périmètre fonctionnel

### 4.1 Intégration — premier jalon
Faire apparaître le module dans Blobora Portal avec une entrée dédiée au menu latéral, une page initiale, l'activation et les droits selon les conventions existantes. L'interface démarre en français. Aucune authentification parallèle.

### 4.2 Stock
Gérer les articles et exemplaires utiles : rails, voitures, pièces, alimentation, manettes, adaptateurs, accessoires de piste et matériel de décor. Attributs minimums : nom, catégorie, quantité, état, référence, système/échelle, compatibilités établies, emplacement et provenance des informations disponible. Examiner le module Stock de Blobora Portal avant réutilisation.

Quantité inconnue n'est pas zéro. Possession, quantité requise, disponibilité, réservation et prêt sont distincts.

### 4.3 Catalogue de rails et circuits 2D
- Utiliser des données traçables en distinguant confirmé, mesuré, estimé et inconnu.
- Démarrer avec la plateforme physique Carrera 1:24 nécessaire aux circuits DIGITAL 132. Les voitures DIGITAL 132 sont à l'échelle 1:32; leurs rails restent sur la plateforme 1:24.
- Décrire les pièces par géométrie et connecteurs établis; ne pas déduire les dimensions du seul nom commercial.
- Concevoir un tracé 2D, placer et orienter les pièces compatibles, contrôler les connexions, mesurer l'encombrement, compter les pièces et signaler les incohérences.
- Ne pas présenter comme constructible un tracé dont les liaisons essentielles restent indéterminées.
- Prévoir sauvegarde, reprise, partage et import/export après choix de formats.

### 4.4 Vue 3D et interaction
Après validation du socle 2D, proposer une vue 3D dérivée du même modèle. Prévoir zoom, rotation, déplacement de caméra et changement de point de vue. Prendre en charge souris/pointeur et tactile; évaluer clavier et manette. Mesurer les performances et fournir un mode de secours lorsque le GPU est insuffisant.

### 4.5 Environnement réel
À terme, représenter pentes, niveaux et contraintes des rails ainsi que l'espace d'une pièce. Les meubles/décors 3D importés nécessitent formats, licences, sécurité, unité et outils de mesure maîtrisés. La géométrie des rails prime sur l'apparence.

### 4.6 Génération locale
Évaluer un générateur local, sans appel à un modèle externe ni consommation de jetons. Contraintes possibles : pièces disponibles, limites de quantité, surface, longueur, voies et difficulté. Toute proposition passe le validateur déterministe; cela ne garantit pas la jouabilité physique.

### 4.7 Association
Les membres, groupes, cotisations et rôles associatifs s'appuient sur les modules appropriés du portail. Blobora SR ne duplique pas ces données.

### 4.8 Simulation
La simulation, le grip, le dérapage, les commandes clavier/manette et l'accélération GPU sont des sujets avancés à étudier séparément. Toute promesse de vitesse ou de réalisme s'appuie sur un modèle explicité et des mesures. Un calcul depuis le régime moteur et le diamètre de roue exige aussi rapports et paramètres connus; une mesure par capteurs précise calibration et incertitude.

## 5. Données et interopérabilité
Choisir les formats après examen des logiciels utilisés, spécifications, licences, fidélité des conversions et maintenance. Évaluer les données tierces avant redistribution. Les exports indiquent les données omises ou approximées.

## 6. Qualité et conformité
L'intégration suit les versions et interfaces du portail. Stockage, migrations, sauvegardes, suppression et journaux suivent ses conventions. Valider les entrées, appliquer le moindre privilège, protéger les actions sensibles et limiter les données personnelles. Prévoir accessibilité clavier, libellés, contraste et interactions tactiles. Les géométries et compatibilités ont une source ou une méthode de mesure. Voir [Qualité et sécurité](QUALITE_SECURITE.md).

## 7. Critères du premier jalon
1. Le module est détecté/activé via le mécanisme normal du portail.
2. Il possède une entrée dédiée au menu latéral et une page d'accueil.
3. Identité et rôles du portail gouvernent l'accès.
4. Les chaînes initiales sont en français et prêtes à traduire.
5. Le changement est livré dans une PR étroite et documentée.
