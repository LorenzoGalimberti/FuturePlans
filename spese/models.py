from django.db import models
from decimal import Decimal


class Categoria(models.Model):
    """Categoria per organizzare le spese"""
    nome = models.CharField(max_length=100, unique=True)
    descrizione = models.TextField(blank=True, null=True)
    predefinita = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorie'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Spesa(models.Model):
    """Modello per tracciare le spese"""
    
    FREQUENZA_CHOICES = [
        ('mensile', 'Mensile'),
        ('annuale', 'Annuale'),
        ('settimanale', 'Settimanale'),
        ('una_tantum', 'Una Tantum'),
    ]
    
    TIPO_CHOICES = [
        ('fissa', 'Fissa'),
        ('variabile', 'Variabile'),
    ]
    
    nome = models.CharField(max_length=200, verbose_name='Nome Spesa')
    categoria = models.ForeignKey(
        Categoria, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='spese',
        verbose_name='Categoria'
    )
    importo = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name='Importo (€)'
    )
    frequenza = models.CharField(
        max_length=20, 
        choices=FREQUENZA_CHOICES,
        default='mensile',
        verbose_name='Frequenza'
    )
    tipo = models.CharField(
        max_length=20,
        choices=TIPO_CHOICES,
        default='fissa',
        verbose_name='Tipo'
    )
    data_pagamento = models.DateField(
        null=True, 
        blank=True,
        verbose_name='Data Pagamento'
    )
    note = models.TextField(blank=True, null=True, verbose_name='Note')
    data_creazione = models.DateTimeField(auto_now_add=True)
    data_modifica = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Spesa'
        verbose_name_plural = 'Spese'
        ordering = ['-data_creazione']
    
    def __str__(self):
        return f"{self.nome} - €{self.importo}"
    
    def importo_mensile(self):
        """Calcola l'importo mensile della spesa in base alla frequenza"""
        importo = float(self.importo)
        
        if self.frequenza == 'mensile':
            return Decimal(str(importo))
        elif self.frequenza == 'annuale':
            return Decimal(str(round(importo / 12, 2)))
        elif self.frequenza == 'settimanale':
            return Decimal(str(round(importo * 52 / 12, 2)))
        elif self.frequenza == 'una_tantum':
            return Decimal('0.00')
        
        return Decimal('0.00')