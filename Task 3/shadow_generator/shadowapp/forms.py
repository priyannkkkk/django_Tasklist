from django import forms

class ShadowForm(forms.Form):
    sentence = forms.CharField(
        label="Enter a sentence",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
