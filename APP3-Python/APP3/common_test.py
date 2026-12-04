import argparse
import itertools as it
import os
import sys
from arbres import *
from arbresphylo import *


def probleme(pb, msg):
    """
    Affiche une courte chaine `pb` en rouge suivie d'un message
    """
    print(f"\033[0;31m{pb}\033[0m: {msg}")     # ]] closing brackets

def erreur(msg):
    """
    Affiche "ERREUR" en rouge suivi d'un message
    """
    probleme("ERREUR", msg)


def succes(msg):
    """
    Affiche "succès" en vert suivi d'un message
    """
    print(f"\033[0;32mSuccès\033[0m : {msg}")     # ]] closing brackets

def ok(msg):
    """
    Affiche un message suivi de "OK" en vert
    """
    print(f"{msg} \033[0;32mOK\033[0m")     # ]] closing brackets

def liste_tests(dir):
    """
    Retourne la liste des fichiers de tests dans un répertoire donné.
    """
    file_liste = os.path.join(dir_acte, "liste.txt")
    if not os.path.exists(file_liste):
        erreur(f"{file_liste} non trouvé")
        exit(1)

    lst = open(file_liste, 'r').readlines()
    tests = []
    for f in lst:
        tests.append(os.path.join(dir_acte, f.strip()))
    return tests



def test_nb_esp_carac(a, filename, expected_nb_espece, expected_nb_carac):
    nb_espece, nb_carac = analyse_arbre(a)
    if nb_espece == expected_nb_espece and nb_carac == expected_nb_carac:
        ok(f"Nombre d'espèces et caractéristiques pour {filename}")
        return True

    if nb_espece != expected_nb_espece:
        erreur(f"pour le fichier {filename}: nombre d'espèces obtenu = {nb_espece} mais on attendait {expected_nb_espece}")
    if nb_espece != expected_nb_espece:
        erreur(f"pour le fichier {filename}: nombre de caracéristiques obtenu = {nb_carac} mais on attendait {expected_nb_carac}")
    return False


def test_list_carac(attendues, trouvees):
    """
    Vérifie si deux listes de caractéristiques ont le même contenu.
    """
    if (attendues is None and trouvees is None):
        ok("")
        return True

    if (attendues is None ):
        erreur(f"on attendait None mais trouvé {trouvees}")
        return False

    if (trouvees is None ):
        erreur(f"on a trouvé None alors qu'on attendait {attendues}")
        return False

    def comp(pair):
        att, tr = pair
        if (att != tr):
            erreur(f"on attendait {att} mais on a trouvé {tr}")
            return False
        elif (att == tr):
            ok(att)
            return True
        elif (not att):
            erreur(f"- {tr} est en trop dans la liste")
            return False
        elif (not tr):
            erreur(f"- {att} n'est pas présent")
            return False

    check = map(comp, it.zip_longest(attendues, trouvees))
    return all(check)

num_acte = 0
nom_acte = None
dir_acte = ""


def configure_acte(num, nom=None):
    global num_acte, nom_acte, dir_acte

    num_acte = num
    if nom is None:
        nom_acte = str(num)

    dir_acte = f"tests_acte{num_acte}"

    # parsing de la ligne de commande
    parser = argparse.ArgumentParser(description=f"Test de l'acte {nom_acte}")

    parser.add_argument(
        "-d",
        "--debug",
        action=argparse.BooleanOptionalAction,
        help="mode debug",
    )

    parser.add_argument(
        "-a",
        "--all",
        action=argparse.BooleanOptionalAction,
        help=f"lance tous les tests de l'acte {nom_acte}",
    )

    parser.add_argument(
        'fichier',
        # metavar='F',
        type=str,
        nargs='?',
        help="Fichier de test à utiliser",
    )

    args = parser.parse_args()

    return args


def test_all(fun_test, acte, name=None):
    global num_acte, nom_acte

    configure_acte(acte, name)

    tests_rates = []
    for f in liste_tests(dir_acte):
        print(f"Test {f}")
        if not fun_test(f):
            tests_rates.append(f)
    if not tests_rates:
        succes(f"Aucune erreur sur l'acte {nom_acte}")
    else:
        num_erreurs = len(tests_rates)
        probleme("Erreurs", f"{num_erreurs} tests ratés dans l'acte {nom_acte}")
        for f in tests_rates:
            print(f"\t{f}")


def run_acte(num_acte, nom_acte, fun_test, a_tester):
    args = configure_acte(num_acte, nom_acte)

    do_all_tests = True  # by default

    if a_tester:  # chaine non vide
        do_all_tests = False

    if args.all:  # --all est plus fort que a_tester
        do_all_tests = True

    if do_all_tests:
        test_all(fun_test, num_acte, nom_acte)
    else:
        fun_test(os.path.join(dir_acte, a_tester))
