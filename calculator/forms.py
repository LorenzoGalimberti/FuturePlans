from django import forms


class MutuoForm(forms.Form):
    stipendio_mensile = forms.DecimalField(
        label='Stipendio Mensile Netto (€)',
        max_digits=10,
        decimal_places=2,
        min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Es: 2000.00'
        })
    )
    
    capitale = forms.DecimalField(
        label='Importo del Mutuo (€)',
        max_digits=12,
        decimal_places=2,
        min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Es: 150000.00'
        })
    )
    
    tasso_annuo = forms.DecimalField(
        label='Tasso di Interesse Annuo (%)',
        max_digits=5,
        decimal_places=2,
        min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Es: 3.50',
            'step': '0.01'
        })
    )
    
    anni = forms.IntegerField(
        label='Durata del Mutuo (anni)',
        min_value=1,
        max_value=50,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Es: 20'
        })
    )
    
    percentuale_stipendio = forms.DecimalField(
        label='Percentuale Massima dello Stipendio (%)',
        max_digits=5,
        decimal_places=2,
        initial=30,
        min_value=0,
        max_value=100,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Es: 30'
        }),
        help_text='Di solito le banche consigliano max 30-35% dello stipendio'
    )