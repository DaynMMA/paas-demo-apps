from datetime import datetime
import socket

from django.db import connection
from django.db.migrations.recorder import MigrationRecorder
from django.http import HttpResponse, JsonResponse
from django.utils.html import escape


def home(request):
    migrations = MigrationRecorder(connection).migration_qs.count()
    hostname = escape(socket.gethostname())
    server_time = escape(datetime.now().astimezone().isoformat(timespec="seconds"))
    return HttpResponse(f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Démo Django</title>
  <style>
    body {{ margin: 0; background: #f4f7f6; color: #18332b; font: 16px/1.5 system-ui, sans-serif; }}
    main {{ max-width: 38rem; margin: 12vh auto; padding: 2rem; background: white; border-radius: 1rem; box-shadow: 0 8px 30px #18332b12; }}
    h1 {{ margin-top: 0; }}
    code {{ color: #176b52; }}
  </style>
</head>
<body><main>
  <h1>PaaS demo — Django</h1>
  <p>Cette petite application Django est déployée par la plateforme.</p>
  <p>Nom de la machine : <code>{hostname}</code></p>
  <p>Heure du serveur : <code>{server_time}</code></p>
  <p>Migrations appliquées : <code>{migrations}</code></p>
  <p>État : <a href="/health">vérifier la santé</a></p>
</main></body>
</html>""")


def health(request):
    return JsonResponse({"status": "ok"})
