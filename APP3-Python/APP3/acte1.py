#!/usr/bin/env python3

from common_test import *

##
# Si vous n'utilisez pas la ligne de commande modifiez les variables suivantes 
# selon vos besoins

# Laisser cette variable vide pour lancer tous les tests de l'acte.
# Changer pour un autre fichiers .test du répertoire tests_acte1/ pour lancer 
# un autre test.

# a_tester = "acte1_arbre-simple.test"   # lance un seul test
a_tester = ""                        # lance tous les tests


def test_file(nomfichier):
    with open(nomfichier, 'r') as f:
        nom_fichier_arbre = f.readline().strip()
        with open(nom_fichier_arbre, 'r') as fa:
            arbre = lire_arbre(fa)
        nb_espece = int(f.readline())
        nb_caracs = int(f.readline())
        return test_nb_esp_carac(arbre, nom_fichier_arbre, nb_espece, nb_caracs)

run_acte(1, "I", test_file, a_tester)
