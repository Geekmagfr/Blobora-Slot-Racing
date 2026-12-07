# Roadmap — Pièces de piste imprimables

Source : [3d-models/track-parts](../../3d-models/track-parts/) ; catalogue commun [shared/track-catalog](../../shared/track-catalog/README.md). Couvre loopings, supports, renforts, transitions, raccords et accessoires. Les sources CAO/paramètres sont maîtres ; STL/3MF sont des exports dérivés.

La méthode commune de [rétro-ingénierie et métrologie](../RETRO_INGENIERIE.md) définit les procédures de scan, de mesure des profils et entraxes, de reconstruction CAO et de contrôle des prototypes. Les références Carrera doivent être mesurées et identifiées par gamme et échelle avant toute déclaration de compatibilité.

| Composant | Livrable | État |
|---|---|---|
| Contexte et règles IA | Contraintes, provenance, validation | Documents présents |
| Spécifications Carrera | Dimensions et profils | Données présentes, mesures à poursuivre |
| Schéma composant | Structure YAML | Présent |
| Bibliothèque paramétrique | loop.single | Paramètres présents ; CAO à réaliser |
| Génération | Sources CAO et exports | À réaliser |
| Tests numériques | Maillage, géométrie, collisions | À réaliser |
| Prototypes | Coupons et assemblages imprimés | À réaliser |
| Essais physiques | Continuité, ajustement, tenue et roulage | À réaliser |

Ordre : mesures ; définition trajectoire/transitions/jonctions ; CAO paramétrique ; contrôles numériques ; coupons/prototypes ; essais sur rails/voitures réels ; consignation des itérations. Ne pas agrandir aveuglément des accessoires Carrera 1:43 pour les rendre compatibles 1:24. Distinguer conception CAO, contrôle numérique, impression et essai physique.
