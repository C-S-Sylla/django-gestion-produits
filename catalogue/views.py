from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Categorie, Produit
from .forms import CategorieForm, ProduitForm

def categorie_list(request):
    categories = Categorie.objects.all()
    return render(request, 'catalogue/categories_list.html', {'categories': categories})


def categorie_add(request):
    if request.method == "POST":
        form = CategorieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Catégorie ajoutée avec succès !")
            return redirect('categorie_list')
    else:
        form = CategorieForm()
    return render(request, 'catalogue/form.html', {'form': form, 'titre': "Ajouter une catégorie"})


def categorie_edit(request, id):
    instance = get_object_or_404(Categorie, id=id)
    form = CategorieForm(request.POST or None, instance=instance)
    if form.is_valid():
        form.save()
        messages.success(request, "Catégorie modifiée !")
        return redirect('categorie_list')
    return render(request, 'catalogue/form.html', {'form': form, 'titre': "Modifier la catégorie"})


def categorie_delete(request, id):
    instance = get_object_or_404(Categorie, id=id)
    if request.method == "POST":
        instance.delete()
        messages.error(request, "Catégorie supprimée.")
        return redirect('categorie_list')
    return render(request, 'catalogue/confirm_delete.html', {'object': instance})


def produit_list(request):
    query = request.GET.get('q')  # Bonus recherche
    if query:
        produits_all = Produit.objects.filter(nom__icontains=query)
    else:
        produits_all = Produit.objects.all().order_by('-id')
    paginator = Paginator(produits_all, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'catalogue/produit_list.html', {'page_obj': page_obj, 'query': query})


def produit_add(request):
    if request.method == "POST":
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Produit ajouté !")
            return redirect('produit_list')
    else:
        form = ProduitForm()
    return render(request, 'catalogue/form.html', {'form': form, 'titre': "Ajouter un produit"})


def produit_edit(request, id):
    instance = get_object_or_404(Produit, id=id)
    form = ProduitForm(request.POST or None, instance=instance)
    if form.is_valid():
        form.save()
        messages.success(request, "Produit mis à jour !")
        return redirect('produit_list')
    return render(request, 'catalogue/form.html', {'form': form, 'titre': "Modifier le produit"})


def produit_delete(request, id):
    instance = get_object_or_404(Produit, id=id)
    if request.method == "POST":
        instance.delete()
        messages.warning(request, "Produit supprimé.")
        return redirect('produit_list')
    return render(request, 'catalogue/confirm_delete.html', {'object': instance})