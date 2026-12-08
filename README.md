# Démo statique

Page HTML minimale avec une feuille CSS et `health.html` contenant `ok`. Il n’y a pas de route JSON, car le PaaS sert ces fichiers directement avec nginx.

La plateforme choisit ce dépôt comme racine web puisque `index.html` s’y trouve. Une page statique ne peut pas lire le nom d’hôte du système : elle affiche le nom d’hôte de l’adresse d’accès et l’heure de l’en-tête HTTP `Date` envoyé par le serveur.
