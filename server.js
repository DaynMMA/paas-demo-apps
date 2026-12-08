const express = require('express');
const os = require('node:os');

const app = express();

app.get('/', (_request, response) => {
  response.type('html').send(`<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Démo Express</title>
  <style>
    body { margin: 0; background: #f4f7f6; color: #18332b; font: 16px/1.5 system-ui, sans-serif; }
    main { max-width: 38rem; margin: 12vh auto; padding: 2rem; background: white; border-radius: 1rem; box-shadow: 0 8px 30px #18332b12; }
    h1 { margin-top: 0; }
    code { color: #176b52; }
  </style>
</head>
<body><main>
  <h1>PaaS demo — Express</h1>
  <p>Cette petite application Express est déployée par la plateforme.</p>
  <p>Nom de la machine : <code>${os.hostname()}</code></p>
  <p>Heure du serveur : <code>${new Date().toISOString()}</code></p>
  <p>État : <a href="/health">vérifier la santé</a></p>
</main></body>
</html>`);
});

app.get('/health', (_request, response) => {
  response.json({ status: 'ok' });
});

const port = Number(process.env.PORT || 3000);
const host = process.env.HOST || '0.0.0.0';
app.listen(port, host, () => {
  console.log(`Application à l’écoute sur ${host}:${port}`);
});
