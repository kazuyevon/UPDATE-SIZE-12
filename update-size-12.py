import requests
import time
import csv
import sys
import os
from datetime import datetime
import json

# Importation de la fonction de connexion centralisée
from login_ing import get_login 

# Récupération des en-têtes d'authentification (API Key et Bearer Token)
# Si get_login() échoue, il retourne None
headers = get_login()
if headers is None:
    # Message d'erreur et arrêt du script en cas d'échec de connexion
    input("Problème de login. Appuyez sur Entrée pour quitter...")
    sys.exit()



# Liste contenant les définitions de formats pour chaque famille de produits Exaprint
# Chaque dictionnaire définit le format ouvert (opened) et fermé (closed) en cm
atelier12 = []
atelier12.append({"family": "BRA4-PIQ-GC", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "BRA5-PIQ-GC", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "14.8", "closedFormatLength": "21"})
atelier12.append({"family": "BRA6-PIQ-GC", "openedFormatWidth": "14.8", "openedFormatLength": "21", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "BRB6-PIQ-GC", "openedFormatWidth": "19.8", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "BRA4-DOS-GC", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "BRA5-DOS-GC", "openedFormatWidth": "14.8", "openedFormatLength": "21", "closedFormatWidth": "14.8", "closedFormatLength": "21"})
atelier12.append({"family": "BRA6-DOS-GC", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})

atelier12.append({"family": "BR21x21-PIQ-GC", "openedFormatWidth": "21", "openedFormatLength": "42", "closedFormatWidth": "21", "closedFormatLength": "21"})
atelier12.append({"family": "BR15x15-PIQ-GC", "openedFormatWidth": "14.8", "openedFormatLength": "29.6", "closedFormatWidth": "14.8", "closedFormatLength": "14.8"})
atelier12.append({"family": "BRA4-PIQ-PC", "openedFormatWidth": "21", "openedFormatLength": "59.4", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "BRA5-PIQ-PC", "openedFormatWidth": "14.8", "openedFormatLength": "42", "closedFormatWidth": "14.8", "closedFormatLength": "21"})
atelier12.append({"family": "CCOMD-1RC", "openedFormatWidth": "8.5", "openedFormatLength": "10.8", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOMDT-1RC", "openedFormatWidth": "8.5", "openedFormatLength": "10.8", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCORD-1RC", "openedFormatWidth": "19.8", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CCORDT-1RC", "openedFormatWidth": "19.8", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CPOSD-1RC", "openedFormatWidth": "14.8", "openedFormatLength": "21", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CPOSDT-1RC", "openedFormatWidth": "14.8", "openedFormatLength": "21", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CPUBD-1RC", "openedFormatWidth": "12.8", "openedFormatLength": "16.4", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CPUBDT-1RC", "openedFormatWidth": "12.8", "openedFormatLength": "16.4", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CCORD-2RR", "openedFormatWidth": "9.9", "openedFormatLength": "42", "closedFormatWidth": "9.9", "closedFormatLength": "14.2"})
atelier12.append({"family": "CCORDT-2RR", "openedFormatWidth": "9.9", "openedFormatLength": "42", "closedFormatWidth": "9.9", "closedFormatLength": "14.2"})
atelier12.append({"family": "CPOSD-2RR", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "10", "closedFormatLength": "10.5"})
atelier12.append({"family": "CPOSDT-2RR", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "10", "closedFormatLength": "10.5"})
atelier12.append({"family": "CPUBD-2RR", "openedFormatWidth": "8.2", "openedFormatLength": "25.6", "closedFormatWidth": "8.2", "closedFormatLength": "8.6"})
atelier12.append({"family": "CPUBDT-2RR", "openedFormatWidth": "8.2", "openedFormatLength": "25.6", "closedFormatWidth": "8.2", "closedFormatLength": "8.6"})
atelier12.append({"family": "CCORD-2RA", "openedFormatWidth": "9.9", "openedFormatLength": "42", "closedFormatWidth": "9.9", "closedFormatLength": "14"})
atelier12.append({"family": "CCORDT-2RA", "openedFormatWidth": "9.9", "openedFormatLength": "42", "closedFormatWidth": "9.9", "closedFormatLength": "14"})
atelier12.append({"family": "CPOSD-2RA", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "9.9", "closedFormatLength": "10.5"})
atelier12.append({"family": "CPOSDT-2RA", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "9.9", "closedFormatLength": "10.5"})
atelier12.append({"family": "CPUBD-2RA", "openedFormatWidth": "8.2", "openedFormatLength": "25.6", "closedFormatWidth": "8.2", "closedFormatLength": "8.53"})
atelier12.append({"family": "CPUBDT-2RA", "openedFormatWidth": "8.2", "openedFormatLength": "25.6", "closedFormatWidth": "8.2", "closedFormatLength": "8.53"})
atelier12.append({"family": "CCORD-2RF", "openedFormatWidth": "9.9", "openedFormatLength": "42", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CCORDT-2RF", "openedFormatWidth": "9.9", "openedFormatLength": "42", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CPOSD-2RF", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "10.5", "closedFormatLength": "14.85"})
atelier12.append({"family": "CPOSDT-2RF", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "10.5", "closedFormatLength": "14.85"})
atelier12.append({"family": "CPUBD-2RF", "openedFormatWidth": "12.8", "openedFormatLength": "16.4", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CPUBDT-2RF", "openedFormatWidth": "12.8", "openedFormatLength": "16.4", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CCOMD-1PRED", "openedFormatWidth": "8.5", "openedFormatLength": "10.8", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOMDT-1PRED", "openedFormatWidth": "8.5", "openedFormatLength": "10.8", "closedFormatWidth": "8.5", "closedFormatLength": "10.8"})
atelier12.append({"family": "CCORD-1PRED", "openedFormatWidth": "19.8", "openedFormatLength": "21", "closedFormatWidth": "19.8", "closedFormatLength": "21"})
atelier12.append({"family": "CCORDT-1PRED", "openedFormatWidth": "19.8", "openedFormatLength": "21", "closedFormatWidth": "19.8", "closedFormatLength": "21"})
atelier12.append({"family": "CPOSD-1PRED", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "10.5", "closedFormatLength": "29.7"})
atelier12.append({"family": "CPOSDT-1PRED", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "10.5", "closedFormatLength": "29.7"})
atelier12.append({"family": "CPUBD-1PRED", "openedFormatWidth": "12.8", "openedFormatLength": "16.4", "closedFormatWidth": "12.8", "closedFormatLength": "16.4"})
atelier12.append({"family": "CPUBDT-1PRED", "openedFormatWidth": "12.8", "openedFormatLength": "16.4", "closedFormatWidth": "12.8", "closedFormatLength": "16.4"})
atelier12.append({"family": "CCOMD-2PRED", "openedFormatWidth": "8.5", "openedFormatLength": "10.8", "closedFormatWidth": "8.5", "closedFormatLength": "10.8"})
atelier12.append({"family": "CCOMDT-2PRED", "openedFormatWidth": "8.5", "openedFormatLength": "10.8", "closedFormatWidth": "8.5", "closedFormatLength": "10.8"})
atelier12.append({"family": "CCORD-2PRED", "openedFormatWidth": "19.8", "openedFormatLength": "21", "closedFormatWidth": "19.8", "closedFormatLength": "21"})
atelier12.append({"family": "CCORDT-2PRED", "openedFormatWidth": "19.8", "openedFormatLength": "21", "closedFormatWidth": "19.8", "closedFormatLength": "21"})
atelier12.append({"family": "CPOSD-2PRED", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "10.5", "closedFormatLength": "29.7"})
atelier12.append({"family": "CPOSDT-2PRED", "openedFormatWidth": "10.5", "openedFormatLength": "29.7", "closedFormatWidth": "10.5", "closedFormatLength": "29.7"})
atelier12.append({"family": "CPUBD-2PRED", "openedFormatWidth": "12.8", "openedFormatLength": "16.4", "closedFormatWidth": "12.8", "closedFormatLength": "16.4"})
atelier12.append({"family": "CPUBDT-2PRED", "openedFormatWidth": "12.8", "openedFormatLength": "16.4", "closedFormatWidth": "12.8", "closedFormatLength": "16.4"})
atelier12.append({"family": "MENU15x42-1RC", "openedFormatWidth": "14.8", "openedFormatLength": "42", "closedFormatWidth": "21", "closedFormatLength": "14.8"})
atelier12.append({"family": "MENU28x30-1RC", "openedFormatWidth": "28", "openedFormatLength": "30", "closedFormatWidth": "15", "closedFormatLength": "28"})
atelier12.append({"family": "MENU31-1RC", "openedFormatWidth": "31", "openedFormatLength": "50", "closedFormatWidth": "25", "closedFormatLength": "31"})
atelier12.append({"family": "MENU63-1RC", "openedFormatWidth": "29.7", "openedFormatLength": "63", "closedFormatWidth": "31.5", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA2-1RC", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "30", "closedFormatLength": "40"})
atelier12.append({"family": "MENUA3-1RC", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA4-1RC", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "14.85", "closedFormatLength": "21"})
atelier12.append({"family": "MENUA5-1RC", "openedFormatWidth": "14.8", "openedFormatLength": "21", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "MENU31-2RA", "openedFormatWidth": "31", "openedFormatLength": "50", "closedFormatWidth": "16.67", "closedFormatLength": "31"})
atelier12.append({"family": "MENU63-2RA", "openedFormatWidth": "29.7", "openedFormatLength": "63", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA2-2RA", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "20", "closedFormatLength": "40"})
atelier12.append({"family": "MENUA3-2RA", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "14", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA4-2RA", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "MENU31-2RF", "openedFormatWidth": "31", "openedFormatLength": "50", "closedFormatWidth": "25", "closedFormatLength": "31"})
atelier12.append({"family": "MENU63-2RF", "openedFormatWidth": "29.7", "openedFormatLength": "63", "closedFormatWidth": "31.5", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA2-2RF", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "30", "closedFormatLength": "40"})
atelier12.append({"family": "MENUA3-2RF", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA4-2RF", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "14.85", "closedFormatLength": "21"})
atelier12.append({"family": "MENU31-2RR", "openedFormatWidth": "31", "openedFormatLength": "50", "closedFormatWidth": "16.77", "closedFormatLength": "31"})
atelier12.append({"family": "MENU63-2RR", "openedFormatWidth": "29.7", "openedFormatLength": "63", "closedFormatWidth": "21.1", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA2-2RR", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "20.1", "closedFormatLength": "40"})
atelier12.append({"family": "MENUA3-2RR", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "14.1", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA4-2RR", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "10", "closedFormatLength": "21"})
atelier12.append({"family": "MENU31-3RA", "openedFormatWidth": "31", "openedFormatLength": "50", "closedFormatWidth": "12.5", "closedFormatLength": "31"})
atelier12.append({"family": "MENU63-3RA", "openedFormatWidth": "29.7", "openedFormatLength": "63", "closedFormatWidth": "15.75", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA2-3RA", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "15", "closedFormatLength": "40"})
atelier12.append({"family": "MENUA3-3RA", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "10.5", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA4-3RA", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "7.43", "closedFormatLength": "21"})
atelier12.append({"family": "MENU31-3RP", "openedFormatWidth": "31", "openedFormatLength": "50", "closedFormatWidth": "12.6", "closedFormatLength": "31"})
atelier12.append({"family": "MENU63-3RP", "openedFormatWidth": "29.7", "openedFormatLength": "63", "closedFormatWidth": "15.85", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA2-3RP", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "15.1", "closedFormatLength": "40"})
atelier12.append({"family": "MENUA3-3RP", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "10.6", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA4-3RP", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "7.53", "closedFormatLength": "21"})
atelier12.append({"family": "MENU31-3RR", "openedFormatWidth": "31", "openedFormatLength": "50", "closedFormatWidth": "12.6", "closedFormatLength": "31"})
atelier12.append({"family": "MENU63-3RR", "openedFormatWidth": "29.7", "openedFormatLength": "63", "closedFormatWidth": "15.85", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA2-3RR", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "15.1", "closedFormatLength": "40"})
atelier12.append({"family": "MENUA3-3RR", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "10.6", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA4-3RR", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "7.53", "closedFormatLength": "21"})
atelier12.append({"family": "MENU14x30-", "openedFormatWidth": "14", "openedFormatLength": "30", "closedFormatWidth": "14", "closedFormatLength": "30"})
atelier12.append({"family": "MENU15x42-", "openedFormatWidth": "14.8", "openedFormatLength": "42", "closedFormatWidth": "14.8", "closedFormatLength": "42"})
atelier12.append({"family": "MENUA3-", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "29.7", "closedFormatLength": "42"})
atelier12.append({"family": "MENUA4-", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "MENUA5-", "openedFormatWidth": "14.8", "openedFormatLength": "21", "closedFormatWidth": "14.8", "closedFormatLength": "21"})
atelier12.append({"family": "C14X14-", "openedFormatWidth": "14", "openedFormatLength": "14", "closedFormatWidth": "14", "closedFormatLength": "14"})
atelier12.append({"family": "CCAR-", "openedFormatWidth": "6.5", "openedFormatLength": "6.5", "closedFormatWidth": "6.5", "closedFormatLength": "6.5"})
atelier12.append({"family": "CCOM-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOMDEC-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOMF-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOMI-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOMT-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOMTRI-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOMV-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CCOR-", "openedFormatWidth": "9.9", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CCORDEC-", "openedFormatWidth": "9.9", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CCORI-", "openedFormatWidth": "9.9", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CCORT-", "openedFormatWidth": "9.9", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CCORTRI-", "openedFormatWidth": "9.9", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CCORV-", "openedFormatWidth": "9.9", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CPOS-", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CPOSDEC-", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CPOSI-", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CPOST-", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CPOSTRI-", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CPOSV-", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CPUB-", "openedFormatWidth": "8.2", "openedFormatLength": "12.8", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CPUBDEC-", "openedFormatWidth": "8.2", "openedFormatLength": "12.8", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CPUBI-", "openedFormatWidth": "8.2", "openedFormatLength": "12.8", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CPUBT-", "openedFormatWidth": "8.2", "openedFormatLength": "12.8", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CPUBTRI-", "openedFormatWidth": "8.2", "openedFormatLength": "12.8", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CPUBV-", "openedFormatWidth": "8.2", "openedFormatLength": "12.8", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "CPVC-", "openedFormatWidth": "5.4", "openedFormatLength": "8.6", "closedFormatWidth": "5.4", "closedFormatLength": "8.6"})
atelier12.append({"family": "LITTLE CARD-", "openedFormatWidth": "2.5", "openedFormatLength": "8.5", "closedFormatWidth": "2.5", "closedFormatLength": "8.5"})
atelier12.append({"family": "MAGNET-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CPOS CT-", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "CCOR CT-", "openedFormatWidth": "9.9", "openedFormatLength": "21", "closedFormatWidth": "9.9", "closedFormatLength": "21"})
atelier12.append({"family": "CCOM CT-", "openedFormatWidth": "5.4", "openedFormatLength": "8.5", "closedFormatWidth": "5.4", "closedFormatLength": "8.5"})
atelier12.append({"family": "CPUB CT-", "openedFormatWidth": "8.2", "openedFormatLength": "12.8", "closedFormatWidth": "8.2", "closedFormatLength": "12.8"})
atelier12.append({"family": "PAN90D-", "openedFormatWidth": "90", "openedFormatLength": "234", "closedFormatWidth": "90", "closedFormatLength": "234"})
atelier12.append({"family": "PAN90B-", "openedFormatWidth": "90", "openedFormatLength": "234", "closedFormatWidth": "90", "closedFormatLength": "234"})
atelier12.append({"family": "PAN30x40-", "openedFormatWidth": "30", "openedFormatLength": "40", "closedFormatWidth": "30", "closedFormatLength": "40"})
atelier12.append({"family": "PAN40x60-", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "40", "closedFormatLength": "60"})
atelier12.append({"family": "PAN50x70-", "openedFormatWidth": "50", "openedFormatLength": "70", "closedFormatWidth": "50", "closedFormatLength": "70"})
atelier12.append({"family": "PAN60x80-", "openedFormatWidth": "60", "openedFormatLength": "80", "closedFormatWidth": "60", "closedFormatLength": "80"})
atelier12.append({"family": "PAN70x100-", "openedFormatWidth": "70", "openedFormatLength": "100", "closedFormatWidth": "70", "closedFormatLength": "100"})
atelier12.append({"family": "PANNEAU65x40-", "openedFormatWidth": "40", "openedFormatLength": "65", "closedFormatWidth": "40", "closedFormatLength": "65"})
atelier12.append({"family": "PANNEAU60x85-", "openedFormatWidth": "60", "openedFormatLength": "85", "closedFormatWidth": "60", "closedFormatLength": "85"})
atelier12.append({"family": "PANNEAU40x105-", "openedFormatWidth": "40", "openedFormatLength": "105", "closedFormatWidth": "40", "closedFormatLength": "105"})
atelier12.append({"family": "PANNEAU LED-", "openedFormatWidth": "60", "openedFormatLength": "72", "closedFormatWidth": "60", "closedFormatLength": "72"})
atelier12.append({"family": "ROLL149-", "openedFormatWidth": "149", "openedFormatLength": "204", "closedFormatWidth": "149", "closedFormatLength": "204"})
atelier12.append({"family": "ROLL84-", "openedFormatWidth": "84", "openedFormatLength": "204", "closedFormatWidth": "84", "closedFormatLength": "204"})
atelier12.append({"family": "ROLL119-", "openedFormatWidth": "119", "openedFormatLength": "204", "closedFormatWidth": "119", "closedFormatLength": "204"})
atelier12.append({"family": "ROLL99-", "openedFormatWidth": "99", "openedFormatLength": "204", "closedFormatWidth": "99", "closedFormatLength": "204"})
atelier12.append({"family": "ROLLA4-", "openedFormatWidth": "21", "openedFormatLength": "31.7", "closedFormatWidth": "21", "closedFormatLength": "31.7"})
atelier12.append({"family": "ROLLA3-", "openedFormatWidth": "30", "openedFormatLength": "44", "closedFormatWidth": "30", "closedFormatLength": "44"})
atelier12.append({"family": "ROLL DBLE-", "openedFormatWidth": "82", "openedFormatLength": "204", "closedFormatWidth": "82", "closedFormatLength": "204"})
atelier12.append({"family": "ECOROLL84-", "openedFormatWidth": "84", "openedFormatLength": "204", "closedFormatWidth": "84", "closedFormatLength": "204"})
atelier12.append({"family": "ROLL198-", "openedFormatWidth": "198", "openedFormatLength": "204", "closedFormatWidth": "198", "closedFormatLength": "204"})
atelier12.append({"family": "ROLL EVOL-", "openedFormatWidth": "84", "openedFormatLength": "204", "closedFormatWidth": "84", "closedFormatLength": "204"})
atelier12.append({"family": "ROLL EXT-", "openedFormatWidth": "85", "openedFormatLength": "202", "closedFormatWidth": "85", "closedFormatLength": "202"})
atelier12.append({"family": "ROLL200x250-", "openedFormatWidth": "200", "openedFormatLength": "250", "closedFormatWidth": "200", "closedFormatLength": "250"})
atelier12.append({"family": "ROLL200x300-", "openedFormatWidth": "200", "openedFormatLength": "300", "closedFormatWidth": "200", "closedFormatLength": "300"})
atelier12.append({"family": "ECOROLL84 OS-", "openedFormatWidth": "84", "openedFormatLength": "204", "closedFormatWidth": "84", "closedFormatLength": "204"})
atelier12.append({"family": "ROLL HT 80-", "openedFormatWidth": "80", "openedFormatLength": "210", "closedFormatWidth": "80", "closedFormatLength": "210"})
atelier12.append({"family": "ROLL CARTON-", "openedFormatWidth": "78.5", "openedFormatLength": "200", "closedFormatWidth": "78.5", "closedFormatLength": "200"})
atelier12.append({"family": "ROLL CARTON", "openedFormatWidth": "78.5", "openedFormatLength": "200", "closedFormatWidth": "78.5", "closedFormatLength": "200"})
atelier12.append({"family": "POCH 22,9x32,4-", "openedFormatWidth": "32.4", "openedFormatLength": "22.9", "closedFormatWidth": "32.4", "closedFormatLength": "22.9"})
atelier12.append({"family": "BRA4 WIREO-GC", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "BRA5 WIREO-GC", "openedFormatWidth": "21", "openedFormatLength": "30", "closedFormatWidth": "15", "closedFormatLength": "21"})
atelier12.append({"family": "BRA4 WIREO-PC", "openedFormatWidth": "21", "openedFormatLength": "59.4", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "BRA5 WIREO-PC", "openedFormatWidth": "15", "openedFormatLength": "42", "closedFormatWidth": "15", "closedFormatLength": "21"})
atelier12.append({"family": "AFF35x50-", "openedFormatWidth": "35", "openedFormatLength": "50", "closedFormatWidth": "35", "closedFormatLength": "50"})
atelier12.append({"family": "AFF50x70-", "openedFormatWidth": "50", "openedFormatLength": "70", "closedFormatWidth": "50", "closedFormatLength": "70"})
atelier12.append({"family": "AFF70x100-", "openedFormatWidth": "70", "openedFormatLength": "100", "closedFormatWidth": "70", "closedFormatLength": "100"})
atelier12.append({"family": "AFF60x80-", "openedFormatWidth": "59.4", "openedFormatLength": "84.1", "closedFormatWidth": "59.4", "closedFormatLength": "84.1"})
atelier12.append({"family": "AFFA4-", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "AFFA3-", "openedFormatWidth": "29.7", "openedFormatLength": "42", "closedFormatWidth": "29.7", "closedFormatLength": "42"})
atelier12.append({"family": "AFFA2-", "openedFormatWidth": "42", "openedFormatLength": "59.4", "closedFormatWidth": "42", "closedFormatLength": "59.4"})
atelier12.append({"family": "AFF120x160-", "openedFormatWidth": "120", "openedFormatLength": "160", "closedFormatWidth": "120", "closedFormatLength": "160"})
atelier12.append({"family": "AFF120x176-", "openedFormatWidth": "120", "openedFormatLength": "176", "closedFormatWidth": "120", "closedFormatLength": "176"})
atelier12.append({"family": "240x160-", "openedFormatWidth": "160", "openedFormatLength": "240", "closedFormatWidth": "160", "closedFormatLength": "240"})
atelier12.append({"family": "AGENDA19,2-", "openedFormatWidth": "19.2", "openedFormatLength": "26.5", "closedFormatWidth": "19.2", "closedFormatLength": "26.5"})
atelier12.append({"family": "SSMAINA2-", "openedFormatWidth": "40", "openedFormatLength": "60", "closedFormatWidth": "40", "closedFormatLength": "60"})
atelier12.append({"family": "SSMAINA3-", "openedFormatWidth": "30", "openedFormatLength": "42", "closedFormatWidth": "30", "closedFormatLength": "42"})
atelier12.append({"family": "BRA4-DOS-GC", "openedFormatWidth": "21", "openedFormatLength": "29.7", "closedFormatWidth": "21", "closedFormatLength": "29.7"})
atelier12.append({"family": "BRA5-DOS-GC", "openedFormatWidth": "14.8", "openedFormatLength": "21", "closedFormatWidth": "14.8", "closedFormatLength": "21"})
atelier12.append({"family": "BRA6-DOS-GC", "openedFormatWidth": "10.5", "openedFormatLength": "14.8", "closedFormatWidth": "10.5", "closedFormatLength": "14.8"})
atelier12.append({"family": "DEP45x21-2PR", "openedFormatWidth": "21", "openedFormatLength": "44.4", "closedFormatWidth": "14.8", "closedFormatLength": "21"})
atelier12.append({"family": "DEP45x21-2PA", "openedFormatWidth": "21", "openedFormatLength": "44.4", "closedFormatWidth": "14.8", "closedFormatLength": "21"})
atelier12.append({"family": "DEP45x21-2RR", "openedFormatWidth": "21", "openedFormatLength": "44.4", "closedFormatWidth": "14.8", "closedFormatLength": "21"})
atelier12.append({"family": "DEP45x21-2RA", "openedFormatWidth": "21", "openedFormatLength": "44.4", "closedFormatWidth": "14.8", "closedFormatLength": "21"})



# Liste des patterns de références (set_id) à ignorer lors du traitement
atelier12_none = ["1RC-1PRED", "1RD-1PRED", "-PORT-", "BRA4 BD", "BRA5 BD","BR21x21 BD", "1RD", "2RDR", "2RDA", "2RDF"]

# Ajout du type de contenu JSON aux en-têtes pour les requêtes de mise à jour
headers.update({'Content-Type': 'application/json'})

# Demande à l'utilisateur de saisir le début d'une référence de produit (ex: CCAR-)
nouvelle_reference = input("Entrez le début de la référence, 4 caractères mini : ")
if len(nouvelle_reference) < 4:
    print("Pas assez de caractère !")
    input("Appuyez sur Entrée pour fermer la console...")
    sys.exit()

count = 0  # Compteur pour le nombre de produits modifiés

# Nettoyage et encodage de la référence saisie pour l'URL
if nouvelle_reference[0] == " ":
    nouvelle_reference = nouvelle_reference[1:]
nouvelle_reference = nouvelle_reference.replace("+", "%2B")
nouvelle_reference = nouvelle_reference.replace(" ", "+")

# URL de recherche initiale des produits par référence
# On demande jusqu'à 1000 produits par défaut pour la première vérification
url_product = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products?page=1&limit=1000&order=-updated_at&search={nouvelle_reference}&contain=ExaprintProductsSize"
response_product = requests.get(url_product,headers=headers)

print("En recherche...")
if response_product.status_code != 200:
    print("Impossible de récupérer la liste de produit.")
    input("Appuyez sur Entrée pour fermer la console...")
    sys.exit()

elif len(response_product.json()["data"]) > 0:
    # Récupération du nombre total de pages pour la pagination
    counter = response_product.json()["pagination"]['page_count']
    product_list_references = []
    
    # Boucle pour récupérer toutes les pages de résultats
    for i in range(counter):
        url_product = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products?page={i}&order=set_id&search={nouvelle_reference}&contain=ExaprintProductsSize"
        response_product = requests.get(url_product,headers=headers)
        product_list_references = product_list_references + response_product.json()["data"]
        
        # Arrêt anticipé si plus de pages
        if response_product.json()["pagination"]["has_next_page"] == False:
            break
    
    # Traitement de chaque produit trouvé
    for product in product_list_references:
        date_now = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        
        # Exclusion des produits correspondant aux patterns dans atelier12_none
        if any(item in product["set_id"] for item in atelier12_none):
            continue
            
        # Initialisation des variables de format
        openedFormatWidth = ""
        openedFormatLength = ""
        closedFormatWidth = ""
        closedFormatLength = ""
        id = product["id"]
        
        # Recherche du format correspondant dans la liste 'atelier12'
        for sample in atelier12:
            # Cas 1 : Correspondance simple (ex: CCAR-)
            if sample["family"] == product["set_id"].split("-")[0] + "-":
                print("Simple : ", sample["family"], " : ", product["set_id"])
                openedFormatWidth = sample["openedFormatWidth"]
                openedFormatLength = sample["openedFormatLength"]
                closedFormatWidth = sample["closedFormatWidth"]
                closedFormatLength = sample["closedFormatLength"]
                break
            
            # Cas 2 : Correspondance par famille avec sous-catégories
            elif sample["family"].split("-")[0] + "-" == product["set_id"].split("-")[0] + "-":
                if sample["family"].split("-")[1] in product["set_id"]:
                    # Vérification d'un troisième niveau si nécessaire (ex: brochures)
                    if len(sample["family"].split("-")) > 2:
                        if sample["family"].split("-")[2] in product["set_id"]:
                            print("Brochure : ", sample["family"], " : ", product["set_id"])
                            openedFormatWidth = sample["openedFormatWidth"]
                            openedFormatLength = sample["openedFormatLength"]
                            closedFormatWidth = sample["closedFormatWidth"]
                            closedFormatLength = sample["closedFormatLength"]
                            break
                    else:
                        # Correspondance sur deux niveaux
                        print("Double : ", sample["family"], " : ", product["set_id"])
                        openedFormatWidth = sample["openedFormatWidth"]
                        openedFormatLength = sample["openedFormatLength"]
                        closedFormatWidth = sample["closedFormatWidth"]
                        closedFormatLength = sample["closedFormatLength"]
                        break

        # Si aucun format n'a été trouvé pour ce produit, on passe au suivant
        if openedFormatWidth == "":
            continue
            
        # Préparation des données JSON pour la création ou la mise à jour
        if product["exaprint_products_size"] is None:
            # Structure pour la création d'une nouvelle taille
            json_data = {
                    "id": product["id"],
                    "set_id": product["set_id"],
                    "product_ref": product["product_ref"],
                    "ing_discount_percent": product["ing_discount_percent"],
                    "created_at": product.get("created_at", date_now),
                    "updated_at": date_now,
                    "exaprint_products_size": {
                        "set_id": product["set_id"],
                        "product_ref": product["product_ref"],
                        "openedFormatLength": openedFormatLength,
                        "openedFormatWidth": openedFormatWidth,
                        "closedFormatLength": closedFormatLength,
                        "closedFormatWidth": closedFormatWidth,
                        "weight": "0.000",
                        "created_at": date_now
                        }
                }
        else:
            # Structure pour la mise à jour d'une taille existante
            json_data = {
                    "id": product["id"],
                    "set_id": product["set_id"],
                    "product_ref": product["product_ref"],
                    "ing_discount_percent": product["ing_discount_percent"],
                    "created_at": product.get("created_at", date_now),
                    "updated_at": date_now,
                    "exaprint_products_size": {
                        "id": product["exaprint_products_size"]["id"],
                        "product_ref": product["exaprint_products_size"]["product_ref"],
                        "set_id": product["exaprint_products_size"]["set_id"],
                        "openedFormatLength": openedFormatLength,
                        "openedFormatWidth": openedFormatWidth,
                        "closedFormatLength": closedFormatLength,
                        "closedFormatWidth": closedFormatWidth,
                        "weight": "0.000",
                        "created_at": product["exaprint_products_size"].get("created_at", date_now)
                    }
                }
                
        # URL de mise à jour spécifique au produit
        url_update = f"https://api.imprimerie-europeenne.com/v1/workshop/exaprint-products/{id}"
        
        # Conversion du dictionnaire en chaîne JSON
        json_str = json.dumps(json_data)
        
        # Envoi de la requête PUT pour mettre à jour les dimensions
        response_update = requests.put(url_update,headers=headers,data=json_str)
        count = count + 1
            
    # Affichage du bilan final
    print("Nombre de produits modifié : ", count)
    input("Appuyez sur Entrée pour fermer la console...")

else:
    # Message si aucun produit n'a été trouvé pour la référence saisie
    print("Impossible de récupérer la liste de produit.")
    input("Appuyez sur Entrée pour fermer la console...")
    sys.exit()
