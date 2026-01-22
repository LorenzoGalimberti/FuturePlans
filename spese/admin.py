from django.contrib import admin
from .models import Categoria, Spesa


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'predefinita', 'descrizione']
    list_filter = ['predefinita']
    search_fields = ['nome', 'descrizione']


@admin.register(Spesa)
class SpesaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'categoria', 'importo', 'frequenza', 'tipo', 'data_pagamento']
    list_filter = ['categoria', 'frequenza', 'tipo']
    search_fields = ['nome', 'note']
    date_hierarchy = 'data_creazione'
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # Modifica
            return ['data_creazione']
        return []