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
do_all_test = True

# Ecrire en dur le nom de fichier à tester
nomfichier = None


def help():
    print ("Usage: ", sys.argv[0], " [-d] <file>")
    print ()
    print ("Options:")
    print ("\t-d\tmode debug")
    print ("\t-all\tlance tous les tests de l'acte III")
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
        espece_a_inserer = f.readline().strip()
        nombre_caracs = int(f.readline())
        if nombre_caracs > 0:
            caracs = f.readline().split()
        else:
            caracs = []
        assert(len(caracs) == nombre_caracs)
        s = Sequence()
        s.from_list(caracs)
        nouvel_arbre = ajouter_espece(arbre, espece_a_inserer, s.tete)
        possible_impossible = f.readline().strip()
        if possible_impossible == "possible":
            possible = True
        elif possible_impossible == "impossible":
            possible = False
        else:
            print("Mauvais format pour {}".format(nomfichier))
            exit(1)
        nombre_especes_arbre = int(f.readline())
        nombre_caracs_arbre = int(f.readline())
        nombre_espece_a_tester = int(f.readline())
        espece_caracs = []
        # Recuperer espece/caracs
        for _ in range(nombre_espece_a_tester):
            espece = f.readline().strip()
            n_caracs = int(f.readline())
            if n_caracs == 0:
                espece_caracs.append((espece, []))
                continue
            else:
                caracs = f.readline().split()
                assert (len(caracs) == n_caracs)
                espece_caracs.append((espece, caracs))
        # Tester
        results = []
        for (espece, caracs) in espece_caracs:
            caracs_dans_arbre = recherche_espece(nouvel_arbre, espece)
            results.append(test_list_carac(caracs, caracs_dans_arbre))
        if not all(results):
            print( "\033[0;31mERREUR\033[0m probleme pour le fichier {}\n".format(nomfichier))
            return False
        return True

if do_all_test:
    sys.argv = [sys.argv[0]]
    configure_acte(3, "III-A")
    test_all(test_file)
else:
    test_file(nomfichier)
