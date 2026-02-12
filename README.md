# Application de Gestion de Produits

Ce projet est une application web développée avec Django permettant de gérer un stock de produits classés par catégories. Il a été réalisé dans le cadre d'un TP pratique.

## Fonctionnalités implémentées

- **Gestion des Catégories** : Ajouter, lister, modifier et supprimer des catégories.
- **Gestion des Produits** : Ajouter, lister, modifier et supprimer des produits.
- **Pagination** : Affichage limité à 5 produits par page pour une meilleure lisibilité.
- **Recherche** : Barre de recherche permettant de filtrer les produits par nom.
- **Design Responsif** : Utilisation de Bootstrap 5 pour l'interface utilisateur.
- **Sécurité** : Validation des formulaires et messages de confirmation (succès/erreur).

## Prérequis

- Python 3.10 ou supérieur
- Pip (gestionnaire de paquets Python)

## Installation et exécution

Suivez les étapes ci-dessous pour lancer le projet sur votre machine locale :

### 1. Préparation de l'environnement
Ouvrez un terminal dans le dossier du projet et créez un environnement virtuel :
```bash
# Création
python -m venv venv

# Activation (Windows)
venv\Scripts\activate
