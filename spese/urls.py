from django.urls import path
from . import views

app_name = 'spese'

urlpatterns = [
    # Dashboard e liste
    path('', views.dashboard_spese, name='dashboard_spese'),
    path('lista/', views.lista_spese, name='lista_spese'),
    
    # CRUD Spese
    path('aggiungi/', views.aggiungi_spesa, name='aggiungi_spesa'),
    path('modifica/<int:pk>/', views.modifica_spesa, name='modifica_spesa'),
    path('elimina/<int:pk>/', views.elimina_spesa, name='elimina_spesa'),
    
    # CRUD Categorie
    path('categorie/', views.lista_categorie, name='lista_categorie'),
    path('categorie/aggiungi/', views.aggiungi_categoria, name='aggiungi_categoria'),
    path('categorie/modifica/<int:pk>/', views.modifica_categoria, name='modifica_categoria'),
    path('categorie/elimina/<int:pk>/', views.elimina_categoria, name='elimina_categoria'),
]