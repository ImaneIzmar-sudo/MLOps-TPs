import requests
import time
import statistics
from concurrent.futures import ThreadPoolExecutor

URL = "http://127.0.0.1:8000/v1/predict"

corps = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}

def tester(i):
    debut = time.perf_counter()
    try:
        r = requests.post(URL, json=corps, timeout=10)
        return r.status_code, (time.perf_counter() - debut) * 1000
    except requests.RequestException:
        return 0, 0

for concurrence in [1, 5, 10, 20]:
    debut = time.perf_counter()

    with ThreadPoolExecutor(max_workers=concurrence) as executor:
        resultats = list(executor.map(tester, range(100)))

    duree = time.perf_counter() - debut
    latences = [t for code, t in resultats if code == 200]

    print("\nConcurrence :", concurrence)
    print("Requetes reussies :", len(latences))
    print("Erreurs :", 100 - len(latences))
    print("Debit :", round(len(latences) / duree, 2), "req/s")

    if latences:
        print("Latence moyenne :", round(statistics.mean(latences), 2), "ms")
        print("Latence maximale :", round(max(latences), 2), "ms")
