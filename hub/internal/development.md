# Architecture et développement

## Project Hub

Le site repose sur MkDocs et des sources Markdown versionnées dans `hub/`.

- `mkdocs.yml` : prévisualisation locale, vitrine et documentation interne.
- `mkdocs.public.yml` : build public limité à `hub/public/`.
- `scripts/hub.py` : serveur local, validation des frontières et build public.
- `requirements-hub.txt` : dépendance facultative MkDocs.

## Architecture produit

Le dépôt est organisé en domaines : plateforme Portal, contrôle de piste, catalogue physique, builder, châssis, pièces imprimables, inventaire et simulation. Chaque domaine conserve sa roadmap et ses documents spécialisés.

Le Project Hub synthétise ces sources pour ses lecteurs ; il ne les remplace pas et ne doit pas devenir une seconde source de vérité.

## Règle éditoriale

La vitrine peut employer le tutoiement, l'humour et les références de la culture slot/geek. Les spécifications et consignes techniques restent formelles, précises et sans ambiguïté.
