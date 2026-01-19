from django.shortcuts import render
from .forms import MutuoForm
from decimal import Decimal


def calcola_rata(capitale, tasso_mensile, numero_rate):
    """
    Calcola la rata mensile del mutuo usando la formula del piano di ammortamento francese.
    
    Formula: R = M * i * (1+i)^N / ((1+i)^N - 1)
    
    Dove:
    - R = rata mensile
    - M = capitale (importo del mutuo)
    - i = tasso di interesse mensile (in decimale)
    - N = numero di rate
    """
    if tasso_mensile == 0:
        # Se il tasso è zero, la rata è semplicemente il capitale diviso per il numero di rate
        return capitale / numero_rate
    
    # Converte in float per i calcoli
    M = float(capitale)
    i = float(tasso_mensile)
    N = int(numero_rate)
    
    # Formula del calcolo della rata
    fattore = (1 + i) ** N
    rata = M * i * fattore / (fattore - 1)
    
    return Decimal(str(round(rata, 2)))


def home(request):
    risultato = None
    
    if request.method == 'POST':
        form = MutuoForm(request.POST)
        if form.is_valid():
            # Recupera i dati dal form
            stipendio_mensile = form.cleaned_data['stipendio_mensile']
            capitale = form.cleaned_data['capitale']
            tasso_annuo = form.cleaned_data['tasso_annuo']
            anni = form.cleaned_data['anni']
            percentuale_stipendio = form.cleaned_data['percentuale_stipendio']
            
            # Calcola il tasso mensile e il numero di rate
            tasso_mensile = tasso_annuo / Decimal('100') / Decimal('12')
            numero_rate = anni * 12
            
            # Calcola la rata mensile
            rata_mensile = calcola_rata(capitale, tasso_mensile, numero_rate)
            
            # Calcola il totale da restituire
            totale_da_restituire = rata_mensile * numero_rate
            
            # Calcola gli interessi totali
            interessi_totali = totale_da_restituire - capitale
            
            # Calcola la percentuale della rata rispetto allo stipendio
            percentuale_rata = (rata_mensile / stipendio_mensile * Decimal('100')).quantize(Decimal('0.01'))
            
            # Determina se il mutuo è sostenibile
            rata_massima_consigliata = stipendio_mensile * percentuale_stipendio / Decimal('100')
            sostenibile = rata_mensile <= rata_massima_consigliata
            
            risultato = {
                'rata_mensile': rata_mensile,
                'numero_rate': numero_rate,
                'totale_da_restituire': totale_da_restituire,
                'interessi_totali': interessi_totali,
                'percentuale_rata': percentuale_rata,
                'sostenibile': sostenibile,
                'rata_massima_consigliata': rata_massima_consigliata,
                'stipendio_mensile': stipendio_mensile,
                'percentuale_stipendio_limite': percentuale_stipendio,
            }
    else:
        form = MutuoForm()
    
    return render(request, 'home.html', {
        'form': form,
        'risultato': risultato
    })
