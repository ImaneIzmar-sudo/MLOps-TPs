import requests
import time
import statistics

url = "http://127.0.0.1:5002/invocations"

data = {
    "dataframe_records": [
        {
            "montant": 2500.0,
            "anciennete": 2,
            "freq_24h": 15,
            "nuit": 1
        }
    ]
}

r = requests.post(url, json=data, timeout=30)
print("HTTP :", r.status_code)
print("Prediction :", r.text)
r.raise_for_status()

latences = []

for i in range(20):
    debut = time.perf_counter()
    r = requests.post(url, json=data, timeout=30)
    r.raise_for_status()
    latences.append((time.perf_counter() - debut) * 1000)

print("Latence moyenne FLAML :", round(statistics.mean(latences), 2), "ms")
print("Latence minimale :", round(min(latences), 2), "ms")
print("Latence maximale :", round(max(latences), 2), "ms")

