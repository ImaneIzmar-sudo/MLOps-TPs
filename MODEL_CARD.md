# Fiche modele - detection-fraude (foret du TP 3)

## Usage prevu
Signaler une transaction pour verification humaine.
Fournir une explication et un contrefactuel au client.

## Usages exclus
Blocage definitif sans revue humaine.
Octroi de credit.

## Donnees
transactions.csv, 5000 lignes, 11.4 % de fraudes.
Version DVC du TP 4.

## Performances
F1 : 0.8636
Precision : 0.8769
Rappel : 0.8507

## Explicabilite
SHAP TreeExplainer pour expliquer les predictions.
Variable principale : montant.
Autres variables : anciennete, nuit et freq_24h.

## Equite
Groupe A : 1.08 % de fausses alertes.
Groupe B : 2.13 % de fausses alertes.
Variable proxy : anciennete.
Les groupes A et B sont fictifs.

## Alternatives interpretables
EBM : F1 = 0.8538.

## Limites connues
- Donnees synthetiques et non representatives de toutes les transactions reelles.
- Risque de fausses alertes.
- Ecart de traitement entre les groupes fictifs A et B.
- Risque de degradation des performances avec le temps.
- Les explications LIME peuvent varier selon la graine aleatoire.
- Les explications ne prouvent pas une relation causale.
- Une validation humaine reste necessaire.

## Revue
Revue prevue dans 6 mois.
