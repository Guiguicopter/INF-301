#!/usr/bin/env python3

from arbres import *
from arbresphylo import *
import sys
import os
from common_test import *

##
# Si vous n'utilisez pas la ligne de commande modifiez les variables suivantes 
# selon vos besoins

# Passer cette variable à True pour lancer tous les tests de l'acte
do_all_test = False

# Ecrire en dur le nom de fichier à tester
nomfichier = None

def help():
    print ("Usage: ", sys.argv[0], " [-d] <file>")
    print ()
    print ("Options:")
    print ("\t-d\tmode debug")
    print ("\t-all\tlance tous les tests de l'acte II")
    exit(1)

if len(sys.argv) < 2 and not nomfichier and not do_all_test :
    help()

arg = 1
while arg < len(sys.argv):
    if sys.argv[arg] == '-h':
        help()

    elif sys.argv[arg] == '-d':
        debug = True

    elif sys.argv[arg] == '-all':
        do_all_test= True

    else:
        nomfichier = sys.argv[arg]

    arg += 1

if nomfichier is None and not do_all_test:
    help()
    exit(1)

def test_file(nomfichier):
    with open(nomfichier, 'r') as f:
        nom_fichier_arbre = f.readline().strip()
        with open(nom_fichier_arbre, 'r') as fa:
            arbre = lire_arbre(fa)
        espece_a_chercher = f.readline().strip()
        present_absent = f.readline().strip()
        if (present_absent == "present"):
            present = True
        elif (present_absent == "absent"):
            present = False
        else:
            print(f"Mauvais format de fichier de test pour {nomfichier}")
            exit(1)
        caracs = recherche_espece(arbre, espece_a_chercher)
        if not present and caracs is None:
            ok(f"{espece_a_chercher} n'est pas present dans {nom_fichier_arbre}, comme prévu")
            return True
        else:
            nombre_carac = int(f.readline())
            expected_caracs = f.readline().split()
            return test_list_carac(expected_caracs, caracs)
        return True

if do_all_test:
    sys.argv = [sys.argv[0]]
    configure_acte(2, "II")
    test_all(test_file)
else:
    test_file(nomfichier)
