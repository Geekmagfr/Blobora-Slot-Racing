# Jalons et critères de livraison

Les jalons suivent [ROADMAP.md](../ROADMAP.md). Une PR vise un jalon ou une tranche explicitement acceptée par le propriétaire.

## Fiche de jalon
- **Identifiant et résultat utilisateur**
- **État** : proposé, en cours, en revue, validé, différé
- **Hors périmètre**
- **Dépendances et décisions à obtenir**
- **Critères d'acceptation observables**
- **Données concernées et sources**
- **Contrôles qualité et sécurité**
- **Risques / limites**
- **Captures demandées** : oui/non

## J0 — Entrée du module dans le portail
**Résultat :** l'utilisateur autorisé ouvre Blobora SR depuis une entrée dédiée du menu latéral.

Avant toute modification, Claude lit dans Blobora Portal les consignes, le chargement des modules, navigation, permissions, routage, langue, migrations et modèle Stock. Aucun chemin d'intégration n'est inventé.

**Critères :**
- Installation/détection selon le contrat du portail.
- Entrée et page utilisables sur ordinateur et téléphone.
- Accès refusé pour un compte non autorisé.
- Français par défaut, chaînes préparées à traduire.
- Contrôles adaptés au contrat découvert; guide d'installation mis à jour.
- Aucun stock, catalogue ou circuit supprimé/migré implicitement.

**PR :** intégrer l'ossature; laisser le schéma du domaine à une PR distincte.

## J1 — Rôles et autorisations
Établir la matrice lecteur/gestionnaire/administrateur. Vérifier les permissions au niveau des routes/API et l'isolation inter-organisation.

## J2 — Stock initial
Comparer les concepts au module Stock existant. Réaliser une tranche verticale : créer, consulter et modifier une référence avec droits et validation. Import/export dans une PR ultérieure.

## J3 — Catalogue validé
Garder les données indépendantes de la vue. Commencer par les profils Carrera nécessaires à DIGITAL 132, avec sources, unités, état de validation et ports. Valider schémas et cohérence avant usage dans le Builder.

## J4 — Éditeur 2D minimal
Assembler un tracé simple avec quelques pièces confirmées. Valider connexions, orientation et fermeture sur cas connus. Sauvegarder/recharger et afficher le bilan matériel. Signaler les inconnues.

## J5+ — Fonctions distinctes
Relation au stock; confort 2D/tactile; vue 3D; relief/environnement; interopérabilité; génération locale; fonctions associatives; simulation.

## Revue et validation
Claude prépare la PR et résume le jalon quand ses critères sont satisfaits. Le propriétaire valide ou demande des corrections. Après validation, Claude donne à ChatGPT l'identifiant, les changements majeurs, les limites, les vérifications réellement exécutées et les chemins des captures. ChatGPT met à jour le mini-site et le changelog. Ajouter une capture seulement sur demande du propriétaire.
