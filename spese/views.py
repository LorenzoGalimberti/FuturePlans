from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum, Count, Q
from decimal import Decimal
from .models import Spesa, Categoria
from .forms import SpesaForm, CategoriaForm


def dashboard_spese(request):
    """Dashboard principale con riepilogo spese"""
    spese = Spesa.objects.all().select_related('categoria')
    
    # Calcolo totali
    totale_mensile = sum([spesa.importo_mensile() for spesa in spese])
    totale_fisse = sum([spesa.importo_mensile() for spesa in spese if spesa.tipo == 'fissa'])
    totale_variabili = sum([spesa.importo_mensile() for spesa in spese if spesa.tipo == 'variabile'])
    
    # Riepilogo per categoria
    categorie_con_totali = []
    categorie = Categoria.objects.all()
    
    for categoria in categorie:
        spese_categoria = spese.filter(categoria=categoria)
        if spese_categoria.exists():
            totale_categoria = sum([spesa.importo_mensile() for spesa in spese_categoria])
            categorie_con_totali.append({
                'categoria': categoria,
                'totale': totale_categoria,
                'numero_spese': spese_categoria.count()
            })
    
    # Spese senza categoria
    spese_senza_categoria = spese.filter(categoria__isnull=True)
    if spese_senza_categoria.exists():
        totale_senza_categoria = sum([spesa.importo_mensile() for spesa in spese_senza_categoria])
        categorie_con_totali.append({
            'categoria': None,
            'totale': totale_senza_categoria,
            'numero_spese': spese_senza_categoria.count()
        })
    
    # Ordina per totale decrescente
    categorie_con_totali.sort(key=lambda x: x['totale'], reverse=True)
    
    context = {
        'spese': spese,
        'totale_mensile': totale_mensile,
        'totale_fisse': totale_fisse,
        'totale_variabili': totale_variabili,
        'categorie_con_totali': categorie_con_totali,
        'numero_spese': spese.count(),
    }
    
    return render(request, 'dashboard_spese.html', context)


def lista_spese(request):
    """Lista di tutte le spese con possibilità di filtrare"""
    spese = Spesa.objects.all().select_related('categoria')
    
    # Filtri
    categoria_id = request.GET.get('categoria')
    tipo = request.GET.get('tipo')
    frequenza = request.GET.get('frequenza')
    
    if categoria_id:
        spese = spese.filter(categoria_id=categoria_id)
    if tipo:
        spese = spese.filter(tipo=tipo)
    if frequenza:
        spese = spese.filter(frequenza=frequenza)
    
    categorie = Categoria.objects.all()
    
    context = {
        'spese': spese,
        'categorie': categorie,
        'filtro_categoria': categoria_id,
        'filtro_tipo': tipo,
        'filtro_frequenza': frequenza,
    }
    
    return render(request, 'lista_spese.html', context)


def aggiungi_spesa(request):
    """Aggiungi una nuova spesa"""
    if request.method == 'POST':
        form = SpesaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Spesa aggiunta con successo!')
            return redirect('spese:dashboard_spese')
    else:
        form = SpesaForm()
    
    return render(request, 'aggiungi_spesa.html', {'form': form})


def modifica_spesa(request, pk):
    """Modifica una spesa esistente"""
    spesa = get_object_or_404(Spesa, pk=pk)
    
    if request.method == 'POST':
        form = SpesaForm(request.POST, instance=spesa)
        if form.is_valid():
            form.save()
            messages.success(request, 'Spesa modificata con successo!')
            return redirect('spese:dashboard_spese')
    else:
        form = SpesaForm(instance=spesa)
    
    return render(request, 'modifica_spesa.html', {'form': form, 'spesa': spesa})


def elimina_spesa(request, pk):
    """Elimina una spesa"""
    spesa = get_object_or_404(Spesa, pk=pk)
    
    if request.method == 'POST':
        nome_spesa = spesa.nome
        spesa.delete()
        messages.success(request, f'Spesa "{nome_spesa}" eliminata con successo!')
        return redirect('spese:dashboard_spese')
    
    return render(request, 'elimina_spesa.html', {'spesa': spesa})


def lista_categorie(request):
    """Lista di tutte le categorie"""
    categorie = Categoria.objects.annotate(
        numero_spese=Count('spese')
    )
    
    context = {
        'categorie': categorie,
    }
    
    return render(request, 'lista_categorie.html', context)


def aggiungi_categoria(request):
    """Aggiungi una nuova categoria"""
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria aggiunta con successo!')
            return redirect('spese:lista_categorie')
    else:
        form = CategoriaForm()
    
    return render(request, 'aggiungi_categoria.html', {'form': form})


def modifica_categoria(request, pk):
    """Modifica una categoria esistente"""
    categoria = get_object_or_404(Categoria, pk=pk)
    
    # Non permettere la modifica di categorie predefinite
    if categoria.predefinita:
        messages.warning(request, 'Non puoi modificare una categoria predefinita!')
        return redirect('spese:lista_categorie')
    
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria modificata con successo!')
            return redirect('spese:lista_categorie')
    else:
        form = CategoriaForm(instance=categoria)
    
    return render(request, 'modifica_categoria.html', {'form': form, 'categoria': categoria})


def elimina_categoria(request, pk):
    """Elimina una categoria"""
    categoria = get_object_or_404(Categoria, pk=pk)
    
    # Non permettere l'eliminazione di categorie predefinite
    if categoria.predefinita:
        messages.warning(request, 'Non puoi eliminare una categoria predefinita!')
        return redirect('spese:lista_categorie')
    
    if request.method == 'POST':
        nome_categoria = categoria.nome
        categoria.delete()
        messages.success(request, f'Categoria "{nome_categoria}" eliminata con successo!')
        return redirect('spese:lista_categorie')
    
    return render(request, 'elimina_categoria.html', {'categoria': categoria})
