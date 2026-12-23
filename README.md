# MLOps - Travaux pratiques

## Presentation

Projet academique realise dans le cadre du module MLOps a l'EMSI Rabat.

**Etudiante :** Imane Izmar
**Formation :** 5eme annee - Intelligence Artificielle et Data Science
**Annee universitaire :** 2026-2027

## Objectif

Mettre en pratique le cycle de vie d'un modele de Machine Learning applique a la detection de fraude bancaire, depuis la preparation des donnees jusqu'au deploiement.

## Travaux pratiques

| TP | Sujet | Technologies |
|---|---|---|
| TP1 | Decouverte du MLOps | Python, MLflow |
| TP2 | Pipeline Machine Learning | MLflow, Scikit-learn |
| TP3 | Registre de modeles | MLflow Model Registry |
| TP4 | Versionnement des donnees | Git, DVC |
| TP5 | AutoML et Low-code | Orange, KNIME |
| TP6 | AutoML et deploiement | H2O, FLAML |
| TP7 | Orchestration | Prefect, DVC |
| TP8 | Explicabilite des modeles | SHAP, LIME, EBM |
| TP9 | Conteneurisation et deploiement | Docker, Kubernetes |
| TP10 | API REST securisee | FastAPI |
| TP11 | Projet final | FastAPI, Flask, Django, React Native, Docker |

## Structure du projet

- src/ : scripts Machine Learning et explicabilite.
- data/ : configuration du versionnement des donnees.
- reports/ : resultats et visualisations.
- fraude-api/ : conteneurisation et Kubernetes.
- tp10-api/ : API REST securisee.
- tp11-projet/ : application finale multiplateforme.
- pipeline.py : pipeline Machine Learning.
- flow_mlops.py : orchestration Prefect.
- dvc.yaml : pipeline DVC.

## Installation

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt

## Execution

    mlflow server --host 127.0.0.1 --port 5000
    python pipeline.py
    dvc repro
    python flow_mlops.py

## Securite

Les cles API, environnements virtuels, bases locales, donnees volumineuses et modeles generes sont exclus du depot.

## Auteur

Imane Izmar - EMSI Rabat
