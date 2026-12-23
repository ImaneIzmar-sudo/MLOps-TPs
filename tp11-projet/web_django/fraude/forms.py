from django import forms

class TransactionForm(forms.Form):
    montant = forms.FloatField(min_value=0.01, max_value=1000000, initial=1800)
    anciennete = forms.IntegerField(min_value=0, max_value=600, initial=30)
    freq_24h = forms.IntegerField(min_value=0, max_value=500, initial=4)
    nuit = forms.TypedChoiceField(
        choices=[(0, "Non"), (1, "Oui")],
        coerce=int,
        initial=1
    )
