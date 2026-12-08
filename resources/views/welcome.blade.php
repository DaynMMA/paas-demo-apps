<!doctype html>
<html lang="fr">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Démo Laravel</title>
    <style>
        body { margin: 0; background: #f4f7f6; color: #18332b; font: 16px/1.5 system-ui, sans-serif; }
        main { max-width: 38rem; margin: 12vh auto; padding: 2rem; background: #fff; border-radius: 1rem; box-shadow: 0 8px 30px #18332b12; }
        h1 { margin-top: 0; }
        code { color: #176b52; }
    </style>
</head>
<body>
<main>
    <h1>PaaS demo — Laravel</h1>
    <p>Cette petite application Laravel est déployée par la plateforme.</p>
    <p>Nom de la machine : <code>{{ gethostname() }}</code></p>
    <p>Version de PHP : <code>{{ PHP_VERSION }}</code></p>
    <p>Heure du serveur : <code>{{ date('Y-m-d H:i:s T') }}</code></p>
    <p>État : <a href="/health">vérifier la santé</a></p>
</main>
</body>
</html>
