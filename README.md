# Mise à jour des formats Exaprint (UPDATE-SIZE-12)

## Problématique Métier

La gestion du catalogue de l'Atelier 12 impose une précision rigoureuse sur les formats techniques. Contrairement à une simple information de taille, l'API de l'atelier exige explicitement les dimensions **ouvertes** et **fermées** pour :
- **Déterminer l'orientation correcte** des produits, notamment pour les dépliants et brochures.
- **Gérer les formats sur mesure**, où la relation entre format ouvert et fermé définit la complexité du produit.
- **Répondre aux exigences techniques de l'API conducteur**, qui utilise ces données pour le pilotage de la production.

**Gain de temps massif :** Effectuer ces mises à jour manuellement sur des milliers de références prendrait plusieurs jours de travail fastidieux et risqué. Ce script automatise l'injection des formats, garantissant une intégrité parfaite des données en quelques minutes seulement.

## Fonctionnement

Le script `update-size-exa.py` effectue les actions suivantes :
1. **Authentification** : Utilise le module centralisé `login_ing.py` pour obtenir les accès API.
2. **Recherche de produits** : Demande à l'utilisateur de saisir un début de référence (ex: `CCAR-`) pour filtrer les produits.
3. **Correspondance des formats** : Compare le `set_id` du produit avec une liste de familles prédéfinies pour déterminer les dimensions correctes.
4. **Mise à jour API** : Envoie une requête `PUT` pour enregistrer les dimensions (ou les créer si elles n'existent pas) dans la table `exaprint_products_size`.

## Installation

Assurez-vous d'avoir Python installé, puis installez la dépendance nécessaire :

```bash
pip install -r requirements.txt
```

## Utilisation

1. Assurez-vous d'avoir un fichier `config.data` valide (non inclus dans le dépôt) ou que le module `login_ing.py` est correctement configuré.
2. Lancez le script :
   ```bash
   python update-size-12.py
   3. Saisissez le début de la référence souhaitée à l'invite de commande.

## Fichiers du projet

- `update-size-12.py` : Script principal de mise à jour des formats.
- `login_ing.py` : Module centralisé pour l'authentification API.
- `del-product.py` : Script utilitaire (probablement pour la suppression de produits).
- `requirements.txt` : Liste des dépendances Python.
- `.gitignore` : Exclusion des fichiers sensibles et temporaires.
