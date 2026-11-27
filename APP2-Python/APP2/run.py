#!/usr/bin/env python3

#################################################################################
# Ce fichier est utilise pour lancer les differents tests fournis avec Curiosity
# Il suffit de commenter ou decommenter l'ajout des tests (voir plus bas).
#################################################################################

import main


# Mode d'affichage:
# - False pour avoir le deplacement de Curiosity dans une fenetre graphique
# - True pour avoir un affichage uniquement dans la console avec des caracteres
ASCII_MODE = True

# Affichage pas a pas:
# - False pour exécuter tous les tests sans pause
# - True pour attendre un appui sur 'Entrée' à chaque étape
DEBUG = True

# Mode silencieux de Curiosity:
# - False pour garder les affichage (pour le debug)
# - True pour desactiver tous les affichages (pour la performance)
SILENT = False
# Note: il faut penser à mettre les affichages dans des conditions:
# if not curiosity.silent_mode:
#     ... code pour affichage ...

# Mode analyse de performance:
# mettre cette variable a True lancer des tests de performance et tracer des 
# courbes de temps d'execution.
# (passe automatiquement DEBUG à False et SILENT à True)
TIME = False
# TIME = True

# Note: vous pouvez activer ou desactiver certains tests: voir plus bas la 
# variable 'all_tests'


# Liste des tests standards a executer. Pour ajouter des tests, decommentez les 
# lignes correspondantes.

TESTS = []

# Acte I
# TESTS.append("simple")

# Acte II
# /!\ Attention, ce test ne vérifie pas que les calculs sont corrects:
# à vous de vérifier votre pile manuellement
# TESTS.append("calculs")

#Acte III:
TESTS.append("mesures")
#TESTS.append("marques")
#TESTS.append("marques-et-mesures")
#TESTS.append("copie")

#Acte IV:
#TESTS.append("if")
#TESTS.append("if-non-depile")
#TESTS.append("empile")
#TESTS.append("imbrique")
#TESTS.append("mysterieuZe")


# Acte V:
#TESTS.append("exec")
#TESTS.append("echanges")

#TESTS.append("boucle")
#TESTS.append("boucle-sans-pile")

#TESTS.append("compteur")
#TESTS.append("clones")

#TESTS.append("rotations")

#TESTS.append("ifignore")


#TESTS.append("boucle-if")
#TESTS.append("boucle-clone")

#TESTS.append("langton")


#Challenges:
#TESTS.append("labyrinthe")
#  => Testez votre code sur AppoLab (utiliser le client interactif de l'APP1).

#TESTS.append("surprise")
#  => Trouvez le mot de passe de l'exercice secret d'AppoLab pour avoir une 
#  part de gâteau.

import os
import time
import multiprocessing
import threading
import _thread as thread

if TIME:
    ASCII_MODE = True # affichage en mode ascii sans la fenetre graphique
    DEBUG = False     # affichage pas a pas (desactive si mesure de temps)
    SILENT = True     # mode silencieux de Curiosity (active si mesure de temps)

# definition des flags dans le main
main.set_args(ASCII_MODE, DEBUG, SILENT)

# Tests classiques
if not TIME:
    for test in TESTS:
        with open(os.path.join("tests", test+".test")) as f:
            main.run_test_file(f)
    exit(0)

##############################################################
# Tout ce qu'il y a dessous concerne les tests de performance
#
#
# decommentez/recommentez les lignes pour les tests de performance
# Si les tests sont trop long, diminuer la taille maximum testée SIZE_MAX ou la 
# valeur du TIMEOUT
all_tests = {
    "base": "(très long sans blocs)",
    "long": "(très long, beaucoup de blocs)",
    "nested": "(très long, beaucoup de blocs imbriqués)",
    "memfree": "(boucle exécutée de nombreuses fois)",
    "piiile": "(très grande pile)",
    }


# Par défaut, attend 60 secondes que le test termine
TIMEOUT = 60

SIZE_INIT = 1000
SIZE_MAX  = 10000000

# Par défaut, génére des graphiques au format .png
# Mettre à False pour désactiver (par exemple si la libraire matplotlib n'est 
# pas disponible).
GRAPHIQUES=True
# GRAPHIQUES=False


if GRAPHIQUES:
    from tests.performance.drawgraph import drawgraph


#
# NOTE: un bug présent dans python > 3.7 sous windows empeche d'utiliser
# le multiprocessing pour les timeout. On utilise donc plutôt le threading
# avec décorateurs de fonctions
#
def launch_test(f):
    # On lance main.run_test_file comme processus à part
    #
    p = multiprocessing.Process(target=main.run_test_file, args=(f,))
    p.start()

    # Attente de TIMEOUT secondes au plus
    p.join(TIMEOUT)

    # Si le process est en vie, on l'arréte (prend trop de temps)
    if p.is_alive():
        print("Timeout apres", TIMEOUT, "secondes d'exécution...")
        p.terminate()
        p.join()
        return False
    return True


def quit_function(fn_name):
    print("Timeout apres", TIMEOUT, "secondes d'exécution...")
    thread.interrupt_main() # raises KeyboardInterrupt

def exit_after(s):
    '''
    use as decorator to exit process if 
    function takes longer than s seconds
    '''
    def outer(fn):
        def inner(*args, **kwargs):
            timer = threading.Timer(s, quit_function, args=[fn.__name__])
            timer.start()
            try:
                result = fn(*args, **kwargs)
            finally:
                timer.cancel()
            return result
        return inner
    return outer


@exit_after(TIMEOUT)
def launch_test_thread(f):
    # On lance main.run_test_file comme processus à part
    try:
        main.run_test_file(f)
    except KeyboardInterrupt:
        return False
    else:
        return True


for testname, _ in all_tests.items():
    temps = []
    sizes = []
    size = SIZE_INIT
    while size < SIZE_MAX:
        filename = os.path.join("tests", "perfs", "test"+testname+str(size)+".test")
        print("Running", filename, end='    ')
        with open(filename) as f:
            start_time = time.time()
            if launch_test_thread(f):
                elapsed = time.time() - start_time
                print("{:0.2f} sec".format(elapsed))
                temps.append(elapsed)
                sizes.append(size)
            else:
                # timeout: ne pas continuer cette série
                break

        size *= 2
    if GRAPHIQUES:
        drawgraph(sizes, temps, mode=testname)
