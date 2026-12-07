# Roadmap — Contrôle de piste et sessions

## Architecture fonctionnelle
- **Blobora Portal** : administration des pilotes, véhicules, profils, paramètres, droits, historique et résultats.
- **Open Lap** : application autonome conservée comme telle ; étude ciblée de sa logique protocole/métier possible sous Apache-2.0.
- **Blobora Race** : PWA de conduite en direct (préparation, départ, chronométrage, tours, secteurs, classement et événements).

## Composants et progression

| Composant | Responsabilité | État |
|---|---|---|
| BLE transport | Découverte, connexion, reconnexion, erreurs | Étude ; implémentation à établir |
| Carrera CU protocol | Trames, commandes, notifications | Étude Open Lap ; tests à établir |
| Firmware capabilities | Détection des capacités | Seuils décrits ; validation matérielle requise |
| Race domain | Pilotes, voitures, sessions, tours, secteurs | Spécification partielle |
| Race engine | Départ, états, chronométrage, événements | À concevoir |
| Portal adapter | Profils, droits, résultats | À concevoir après audit Portal |
| Blobora Race PWA | Interface de course en direct | À concevoir |
| Open Lap compatibility | Réutilisation/interopérabilité | Étude existante ; stratégie à confirmer |

## Lots J2
1. R2.1 audit Open Lap, dépendances et licence.
2. R2.2 contrats de domaine et responsabilités Portal/PWA.
3. R2.3 transport BLE et matrice navigateurs/appareils.
4. R2.4 protocole Carrera, tests trames et firmwares.
5. R2.5 simulateur logiciel d'adaptateur/Control Unit.
6. R2.6 service et adaptateur Portal.
7. R2.7 PWA Blobora Race.
8. R2.8 essais avec adaptateur Carrera Bluetooth Connect et piste réelle.

Cibles fonctionnelles : essais libres, qualifications, courses aux tours/temps, chronométrage, secteurs, classements, annonces, paramètres voiture et commandes de piste lorsque matériel/firmware les expose.

Web Bluetooth dépend du navigateur et du contexte sécurisé ; aucune compatibilité universelle, surtout mobile, ne doit être promise. L'étude existante cite firmware 5331+ (feux/pace car) et 5336+ (Check Lane S1/S2/S3) : seuils à confirmer sur matériel ciblé, pas certification générale.

Open Lap : https://github.com/tkem/openlap. Conserver copyrights, licence Apache-2.0, NOTICE éventuel et signaler les modifications. Ne pas présumer que l'interface Angular/Ionic/Cordova est réutilisable dans Portal.

Séparer tests unitaires, simulation logicielle, BLE sur adaptateur, Control Unit et validation sur piste réelle.
