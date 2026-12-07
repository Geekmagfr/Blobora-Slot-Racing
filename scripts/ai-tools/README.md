# Scripts locaux — AI Tools

Outils déterministes destinés à réduire les opérations répétitives et le bruit dans le contexte des agents IA.

## État A1

- Inventaire de dépôt disponible via le scanner historique et la CLI commune.
- CLI commune avec sous-commandes et formats de sortie normalisés.
- Validation locale des liens Markdown et ancres.
- Rapports JSON et Markdown ; résumé court par défaut.
- Tests automatisés A0 et A1.
- Bibliothèque standard Python uniquement ; aucun accès réseau.
- Lecture seule sur les sources ; rapports limités à .local/.

## CLI commune

Depuis la racine du dépôt :

~~~bash
# Inventaire : résumé court
python3 scripts/ai-tools/cli.py inventory

# Inventaire : rapport JSON sur stdout
python3 scripts/ai-tools/cli.py --format json inventory

# Inventaire : rapport complet conservé localement
python3 scripts/ai-tools/cli.py --output .local/reports/inventory.json inventory

# Vérifier tous les fichiers Markdown
python3 scripts/ai-tools/cli.py validate-docs

# Vérifier uniquement la documentation de workflow
python3 scripts/ai-tools/cli.py validate-docs --path docs/ai-workflow

# Rapport Markdown détaillé
python3 scripts/ai-tools/cli.py --output .local/reports/docs.md validate-docs

# Aide
python3 scripts/ai-tools/cli.py --help
python3 scripts/ai-tools/cli.py validate-docs --help
~~~

Options globales (par exemple --format et --output) à placer avant la sous-commande. Le format du rapport écrit est déterminé par l'extension .md ; les autres extensions produisent du JSON.

## Validateur documentaire

Le validateur contrôle les liens locaux relatifs, les cibles absentes, les ancres de titres Markdown et les identifiants HTML explicites. Il ignore les liens externes et ne fait aucune requête réseau. Les blocs de code clôturés sont ignorés.

Codes de retour :
- 0 : contrôle exécuté sans anomalie ;
- 1 : contrôle exécuté, anomalies documentaires détectées ;
- 2 : erreur d'utilisation ou d'exécution.

Les ancres sont calculées selon une approximation des règles GitHub. Les syntaxes Markdown complexes, les liens référencés et les extensions de plateforme peuvent nécessiter une revue complémentaire.

## Rapports

Les rapports détaillés contiennent le nom/version de l'outil, la date, le commit Git si disponible, les paramètres, les compteurs, les anomalies et les limites. Le résumé destiné à l'agent évite de charger le rapport complet ; ouvrir le JSON ou Markdown seulement si nécessaire.

Les rapports ne peuvent être écrits que sous .local/, répertoire ignoré par Git. Ne pas publier un rapport d'inventaire sans vérifier qu'il ne révèle pas de chemins locaux ou d'informations sensibles.

## Tests

Python 3.10+ et bibliothèque standard uniquement :

~~~bash
python3 -m unittest discover -s scripts/ai-tools/tests -v
~~~

Les tests couvrent le scanner A0, les liens valides, les cibles et ancres absentes, l'exclusion des liens dans les blocs de code et la protection du répertoire de rapports.

Voir le contrat des outils locaux dans docs/ai-workflow/LOCAL_TOOLING.md et la roadmap INFRA-AI dans docs/ai-workflow/ROADMAP.md.
