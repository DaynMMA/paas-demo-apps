from datetime import datetime
import socket

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Démo Flask</title>
  <style>
    body {{ margin: 0; background: #f4f7f6; color: #18332b; font: 16px/1.5 system-ui, sans-serif; }}
    main {{ max-width: 38rem; margin: 12vh auto; padding: 2rem; background: white; border-radius: 1rem; box-shadow: 0 8px 30px #18332b12; }}
    h1 {{ margin-top: 0; }}
    code {{ color: #176b52; }}
  </style>
</head>
<body><main>
  <h1>PaaS demo — Flask</h1>
  <p>Cette petite application Flask est déployée par la plateforme.</p>
  <p>Nom de la machine : <code>{socket.gethostname()}</code></p>
  <p>Heure du serveur : <code>{datetime.now().astimezone().isoformat(timespec="seconds")}</code></p>
  <p>État : <a href="/health">vérifier la santé</a></p>
</main></body>
</html>"""


@app.get("/health")
def health():
    return jsonify(status="ok")
