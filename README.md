# Démo Django

Projet Django 5.2 minimal avec administration, base SQLite, compteur de migrations et endpoint `/health` en JSON.

La plateforme crée l’environnement Python, installe `requirements.txt`, exécute les migrations, collecte les fichiers statiques et lance Gunicorn sur `demo.wsgi:application`. La branche doit contenir `manage.py` et l’unique module `demo/wsgi.py` à sa racine.
