# Exploitation et maintenance

Le Project Hub est un site statique généré localement. Il ne nécessite ni base de données ni service applicatif permanent.

## Commandes

```bash
python3 scripts/hub.py validate
python3 scripts/hub.py
python3 scripts/hub.py build-public
```

Les sorties et journaux sont sous `.local/`, ignoré par Git. Le serveur local écoute uniquement sur `127.0.0.1`.

## Publication

Après revue humaine, publier uniquement le contenu de `.local/hub-public/`. Ne jamais publier le build local complet, qui inclut la documentation interne.
