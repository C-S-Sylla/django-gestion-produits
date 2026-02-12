from django.urls import path
from . import views

urlpatterns = [
    path('', views.produit_list, name='produit_list'),

    path('categories/', views.categorie_list, name='categorie_list'),
    path('produits/', views.produit_list, name='produit_list'),
    path('categories/ajouter/', views.categorie_add, name='categorie_add'),
    path('categories/modifier/<int:id>/', views.categorie_edit, name='categorie_edit'),
    path('categories/supprimer/<int:id>/', views.categorie_delete, name='categorie_delete'),

    path('produits/ajouter/', views.produit_add, name='produit_add'),
    path('produits/modifier/<int:id>/', views.produit_edit, name='produit_edit'),
    path('produits/supprimer/<int:id>/', views.produit_delete, name='produit_delete'),
]