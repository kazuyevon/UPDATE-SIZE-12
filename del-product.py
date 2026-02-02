import requests
import time
import csv
import sys
import os
from login_ing import get_login

headers = get_login()
if headers is None:
    input("Problème de login")
    sys.exit()

# Demande le début d'une référence
nouvelle_reference = "CPUB"
# nouvelle_reference = input("Entrez le début de la référence, 5 caractères mini : ")
# if len(nouvelle_reference < 5:
#     print("Pas assez de caractère !")
#     input("Appuyez sur Entrée pour fermer la console...")
#     sys.exit()

#url_product = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products?page=1&limit=25&order=set_id&search=PLI&contain=ExaprintProductsSize"
url_product = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products?&order=set_id&search={nouvelle_reference}&contain=ExaprintProductsSize"
response_product = requests.get(url_product,headers=headers)
if response_product.status_code != 200:
    print("Impossible de récupérer la liste de produit.")
    input("Appuyez sur Entrée pour fermer la console...")
    sys.exit()
elif len(response_product.json()['data']) > 0:
    # prend le nombre d'enregistrement et le divise par le nombre d'enregistrement par page pour déterminer le nombre de page
    counter = response_product.json()["pagination"]['page_count']
    product_list_references = []
    count_product = 0
    for i in range(counter):

        url_product = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products?page={i}&order=set_id&search={nouvelle_reference}&contain=ExaprintProductsSize"
        response_product = requests.get(url_product,headers=headers)
        count_product = count_product + len(response_product.json()["data"])
        product_list_references = product_list_references + response_product.json()["data"]

        # Si plus de page suiavnte annoncé, arrête la boucle
        if response_product.json()["pagination"]["has_next_page"] == False:
            break
        pass
    print(f"Nombre de produits scannés : {count_product}")
    for product in product_list_references:
        
        if "-PORT-" not in product["set_id"]:
            if product['exaprint_products_size'] is not None:
                if product['exaprint_products_size']['created_at'] is None:
                    id_size = str(product['exaprint_products_size']['id'])
                    url_delete = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products-size/{id_size}"
            
            
                    response_delete = requests.delete(url_delete,headers=headers)
                    if response_delete.status_code != 200:
                        print("Impossible de supprimer le produit. product_ref : ", id_size)
                        #input("Appuyez sur Entrée pour fermer la console...")
                        #sys.exit()
                    else:
                        print("Suppression ok : ", id_size, "Produit : ", product["set_id"])
                    