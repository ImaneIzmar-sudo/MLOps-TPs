import requests
import time
import statistics

donnees = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}

apis = {
    "Flask": "http://127.0.0.1:5050/predict",
    "FastAPI": "http://127.0.0.1:8000/predict"
}

for nom, url in apis.items():
    latences = []
    erreurs = 0

    print(f"\nTest de {nom}...")

    for i in range(100):
        debut = time.perf_counter()
        try:
            r = requests.post(url, json=donnees, timeout=10)
            duree = (time.perf_counter() - debut) * 1000
            if r.status_code == 200:
                latences.append(duree)
            else:
                erreurs += 1
        except requests.RequestException:
            erreurs += 1

    print("Requetes reussies :", len(latences))
    print("Erreurs :", erreurs)

    if latences:
        print("Latence moyenne :", round(statistics.mean(latences), 2), "ms")
        print("Latence minimale :", round(min(latences), 2), "ms")
        print("Latence maximale :", round(max(latences), 2), "ms")
