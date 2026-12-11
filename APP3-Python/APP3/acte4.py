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
nomfichier = "./tests_acte4/acte4_arbre-simple.test_2"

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
        carac_a_inserer = f.readline().strip()
        nombre_espece_with_carac = int(f.readline())
        if nombre_espece_with_carac > 0:
            especes_with_carac = f.readline().split()
        else:
            especes_with_carac = []
        assert(len(especes_with_carac) == nombre_espece_with_carac)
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
        s = Sequence()
        s.from_list(especes_with_carac)
        nouvel_arbre, res =ajouter_carac(arbre, carac_a_inserer, s)
        if not possible and not res:
            print("Impossible d'inserer {} à {}, comme prévu".format(carac_a_inserer, nom_fichier_arbre))
        elif possible and not res:
            print("Test {} : Insertion de {} à {} a raté mais elle aurait du être possible".format(
                nomfichier, carac_a_inserer, nom_fichier_arbre))
            return False
        results = []
        for (espece, caracs) in espece_caracs:
            caracs_dans_arbre = recherche_espece(nouvel_arbre, espece)
            results.append(test_list_carac(caracs, caracs_dans_arbre))
        if not all(results):
            print( "\033[0;31mERREUR\033[0m probleme pour le fichier {}".format(nomfichier))
            return False
        print(" Test {} : \033[0;32mOK\033[0m".format(nomfichier))
        return True
            

if do_all_test:
    sys.argv = [sys.argv[0]]
    configure_acte("4", "IV")
    tests_rates = []
    for test_path in liste_tests(dir_acte):
        f = os.path.basename(test_path)
        if not test_file(test_path):
            tests_rates.append(f)
    if not tests_rates:
        print("\033[0;32mSuccès \033[0m: Aucune Erreur sur l'acte 4 !")
    else:
        num_erreurs = len(tests_rates)
        print("\033[0;33mErreurs:\033[0m Trouvé {} erreurs dans l'acte 4".format(num_erreurs))
        print("\033[0;33mTests ratés :\033[0m".format(num_erreurs))
        for f in tests_rates:
            print("\ttests_acte4/{}".format(f))
else:
    test_file(nomfichier)
