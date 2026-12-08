# Démo Laravel

Application Laravel 13 minimale avec une page d’accueil affichant le nom de la machine, la version de PHP et l’heure du serveur. L’endpoint `/health` renvoie `{"status":"ok"}`.

La plateforme installe les dépendances Composer, prépare `.env`, exécute les migrations et configure PHP-FPM avec nginx. La branche doit contenir le projet Laravel complet à sa racine.
