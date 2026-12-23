import os
import requests
from flask import Flask, request, render_template_string
from dotenv import load_dotenv

load_dotenv("../api/.env")

app = Flask(__name__)
API_URL = "http://127.0.0.1:8011"
API_KEY = os.getenv("API_KEY")

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Detection de fraude</title>
<style>
body{font-family:Arial;background:#eef2f7;padding:40px}
.card{background:white;max-width:450px;margin:auto;padding:30px;border-radius:15px}
input,select,button{width:100%;padding:12px;margin:8px 0;box-sizing:border-box}
button{background:#2563eb;color:white;border:0;border-radius:8px;cursor:pointer}
</style>
</head>
<body>
<div class="card">
<h2>Detection de fraude bancaire</h2>
<form method="POST">
<label>Montant</label>
<input name="montant" type="number" min="1" step="0.01" value="1800" required>
<label>Anciennete</label>
<input name="anciennete" type="number" min="0" value="30" required>
<label>Frequence sur 24h</label>
<input name="freq_24h" type="number" min="0" value="4" required>
<label>Transaction nocturne</label>
<select name="nuit">
<option value="0">Non</option>
<option value="1">Oui</option>
</select>
<button>Analyser la transaction</button>
</form>
{% if resultat %}
<h3>{{ resultat }}</h3>
{% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    resultat = None

    if request.method == "POST":
        try:
            donnees = {
                "montant": float(request.form["montant"]),
                "anciennete": int(request.form["anciennete"]),
                "freq_24h": int(request.form["freq_24h"]),
                "nuit": int(request.form["nuit"])
            }

            r = requests.post(
                API_URL + "/v1/predict",
                json=donnees,
                headers={"X-API-Key": API_KEY},
                timeout=10
            )

            if r.status_code == 200:
                d = r.json()
                statut = "Fraude detectee" if d["fraude"] else "Transaction normale"
                resultat = f'{statut} - Probabilite : {d["probabilite"] * 100:.2f}%'
            else:
                resultat = f"Erreur API : {r.status_code}"

        except (requests.RequestException, ValueError):
            resultat = "Erreur de communication ou donnees invalides"

    return render_template_string(HTML, resultat=resultat)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8090)

