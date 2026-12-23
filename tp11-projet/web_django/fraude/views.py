import os
import requests
from pathlib import Path
from dotenv import load_dotenv
from django.shortcuts import render
from .forms import TransactionForm
from .models import Verification

load_dotenv(Path(__file__).resolve().parents[2] / "api" / ".env")

def index(request):
    form = TransactionForm(request.POST or None)
    resultat = None
    erreur = None

    if request.method == "POST" and form.is_valid():
        try:
            r = requests.post(
                os.getenv("API_URL", "http://127.0.0.1:8011") + "/v1/predict",
                json=form.cleaned_data,
                headers={"X-API-Key": os.getenv("API_KEY", "")},
                timeout=10
            )
            r.raise_for_status()
            resultat = r.json()

            Verification.objects.create(
                **form.cleaned_data,
                fraude=resultat["fraude"],
                probabilite=resultat["probabilite"],
                id_requete=resultat["id_requete"]
            )
        except requests.RequestException as e:
            erreur = str(e)

    return render(request, "index.html", {
        "form": form,
        "resultat": resultat,
        "erreur": erreur,
        "historique": Verification.objects.order_by("-id")[:10]
    })
