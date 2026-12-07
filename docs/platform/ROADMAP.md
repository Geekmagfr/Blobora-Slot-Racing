# Roadmap — Plateforme Blobora SR

Périmètre : module [Blobora Portal](https://github.com/Geekmagfr/Blobora-Portal), contrats de modules, navigation, identité, organisations, permissions, API, stockage, traductions et journalisation.

| Composant | Livrable | État |
|---|---|---|
| Découverte du module | Chargement, activation, navigation | Contrat à vérifier dans Portal |
| Services partagés | Identité, organisation, permissions, stockage | À auditer |
| API domaine | Contrats inventaire, catalogue et course | À concevoir après inspection |
| Administration | Référentiels et paramètres | À réaliser |
| Adaptateur Race | Échanges PWA et résultats | Dépend de J2 |

Jalons : J0 intégration ; J1 permissions ; J2 adaptateur de course ; J12 intégration associative. Ne pas dupliquer comptes, membres, permissions ou stock sans décision motivée. Toute action sensible est autorisée côté serveur. Les choix API/stockage sont documentés avant implémentation.
