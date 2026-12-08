# Démo Flask

Petite application Flask avec une page d’accueil, le nom de la machine et l’heure du serveur. L’endpoint `/health` renvoie un état JSON.

La plateforme installe les dépendances de `requirements.txt`, ajoute Gunicorn, puis lance `app:app` sur le port interne 8000. La branche doit contenir `app.py` à sa racine.
