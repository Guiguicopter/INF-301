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
        with open('_tmp', 'w') as ftest:
            save_stdout = sys.stdout
            sys.stdout = ftest
            afficher_par_niveau(arbre)
            sys.stdout = save_stdout
        with open('_tmp', 'r') as ftest:
            for line_f in f.readlines():
                line_test = ftest.readline().strip()
                if line_test != line_f.strip():
                    print( "\033[0;31mERREUR\033[0m Sortie incorrecte pour le fichier {}\nAttendu : {}\n Trouvé : {}".format(nomfichier, line_f, line_test))
                    return False
        return True
            

if do_all_test:
    sys.argv = [sys.argv[0]]
    configure_acte("3b", "III-B")
    tests_rates = []
    for test_path in liste_tests(dir_acte):
        f = os.path.basename(test_path)
        if not test_file(test_path):
            tests_rates.append(f)
    if not tests_rates:
        print("\033[0;32mSuccès \033[0m: Aucune Erreur sur l'acte 3-B !")
    else:
        num_erreurs = len(tests_rates)
        print("\033[0;33mErreurs:\033[0m Trouvé {} erreurs dans l'acte 3-B".format(num_erreurs))
        print("\033[0;33mTests ratés :\033[0m".format(num_erreurs))
        for f in tests_rates:
            print("\ttests_acte3b/{}".format(f))
else:
    test_file(nomfichier)
