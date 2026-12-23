import pytest
import requests

URL = "http://127.0.0.1:8000"

CORPS = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}

def test_health():
    r = requests.get(URL + "/health")
    assert r.status_code == 200
    assert r.json()["modele_charge"] is True

def test_model_info():
    r = requests.get(URL + "/v1/model-info")
    assert r.status_code == 200

def test_prediction():
    r = requests.post(URL + "/v1/predict", json=CORPS)
    assert r.status_code == 200
    assert 0 <= r.json()["probabilite"] <= 1

@pytest.mark.parametrize("modification", [
    {"montant": -100},
    {"montant": "abc"},
    {"nuit": 5},
    {"anciennete": -1},
    {"freq_24h": 501},
    {"inconnu": 10}
])
def test_donnees_invalides(modification):
    r = requests.post(URL + "/v1/predict", json={**CORPS, **modification})
    assert r.status_code == 422

def test_champ_manquant():
    corps = CORPS.copy()
    del corps["nuit"]
    r = requests.post(URL + "/v1/predict", json=corps)
    assert r.status_code == 422
