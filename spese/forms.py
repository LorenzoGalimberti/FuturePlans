from django import forms
from .models import Categoria, Spesa


class CategoriaForm(forms.ModelForm):
    """Form per creare/modificare categorie"""
    
    class Meta:
        model = Categoria
        fields = ['nome', 'descrizione']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Es: Casa, Trasporti, Svago'
            }),
            'descrizione': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descrizione opzionale'
            }),
        }


class SpesaForm(forms.ModelForm):
    """Form per creare/modificare spese"""
    
    class Meta:
        model = Spesa
        fields = ['nome', 'categoria', 'importo', 'frequenza', 'tipo', 'data_pagamento', 'note']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Es: Affitto, Bolletta luce, Spesa alimentare'
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-control'
            }),
            'importo': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Es: 500.00',
                'step': '0.01'
            }),
            'frequenza': forms.Select(attrs={
                'class': 'form-control'
            }),
            'tipo': forms.Select(attrs={
                'class': 'form-control'
            }),
            'data_pagamento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'note': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Note aggiuntive (opzionale)'
            }),
        }