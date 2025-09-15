from django import forms
from .models import Symptom

class DiagnosisForm(forms.Form):
    user_name = forms.CharField(
        label="Nama Anda",
        min_length=3,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control bg-dark text-light border-warning',
            'placeholder': 'Masukkan nama Anda',
        })
    )
    symptoms = forms.ModelMultipleChoiceField(
        queryset=Symptom.objects.all(),
        widget=forms.SelectMultiple(attrs={
            'class': 'form-control bg-dark text-light border-warning',
            'id': 'symptoms'
        }),
        required=True
    )
