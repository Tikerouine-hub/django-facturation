# 🧾 Django - Gestion de Produits & Facturation

---

## 📌 Description

Application web développée avec Django permettant de gérer des produits et de générer des factures contenant plusieurs produits avec quantités et calcul automatique du total.

Ce projet met en œuvre les bases du développement web avec Django : CRUD, relations entre modèles, pagination et gestion de données.

---

## 🎯 Objectifs

- Gérer un catalogue de produits
- Créer des factures contenant plusieurs produits
- Associer une quantité à chaque produit dans une facture
- Calculer automatiquement le total d’une facture
- Gérer la cohérence des données entre produits et factures

---

## ⚙️ Fonctionnalités

### 📦 Gestion des produits
- Ajouter un produit
- Modifier un produit
- Supprimer un produit (avec protection si utilisé dans une facture)
- Afficher la liste des produits avec pagination

### 🧾 Gestion des factures
- Créer une facture
- Ajouter plusieurs produits à une facture
- Définir les quantités par produit
- Calcul automatique du total
- Affichage du détail d’une facture

---

## 🧠 Architecture du projet

### 📦 Modèle Product
- name (nom du produit)
- price (prix)
- expiry_date (date de péremption)

### 🧾 Modèle Invoice
- created_at (date de création)
- relation avec InvoiceItem

### 🔗 Modèle InvoiceItem
- product (ForeignKey vers Product)
- invoice (ForeignKey vers Invoice)
- quantity

👉 Relation :  
Une facture contient plusieurs produits via une table intermédiaire (`InvoiceItem`)

---

## 🌐 URLs de l’application

### 📦 Produits
- Liste des produits : `/products/`
- Créer un produit : `/products/create/`
- Modifier un produit : `/products/update/<id>/`
- Supprimer un produit : `/products/delete/<id>/`

### 🧾 Factures
- Liste des factures : `/invoices/`
- Créer une facture : `/invoices/create/`
- Détail d’une facture : `/invoices/<id>/`

---

## 🧭 Navigation rapide

| Fonction | URL |
|----------|-----|
| Liste produits | /products/ |
| Ajouter produit | /products/create/ |
| Liste factures | /invoices/ |
| Créer facture | /invoices/create/ |
| Détail facture | /invoices/<id>/ |

---

## 🧠 Choix techniques

- Django ORM pour la gestion des données
- Relations ForeignKey pour la gestion des factures
- Protection des données avec `PROTECT`
- Pagination pour améliorer l’affichage des produits
- Architecture MVC (Model - View - Template)

---

## 🚀 Installation du projet

```bash
git clone https://github.com/ton-username/django-facturation.git
cd django-facturation
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
