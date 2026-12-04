from listes import *
from curiosity import *
import curiosity


def stop():
    input('Appuyer sur entrée pour continuer...')

def interprete (cur, prog, debug=False):


    if debug:
        stop()



# Version temporaire a remplacer par
#   - une lecture des commandes dans la liste chainee
# suivie par
#   - une interpretation des commandes lues (partie fournie)


    print ("Programme: ",end='')
    affiche (prog)
    #
    print ("\n>>>>>>>>>>> A Faire : interprete.py/interprete() <<<<<<<<<<<<<<<<\n");
    debug = True
    #
    if debug:
        stop()
    # pour les commandes de prog lues en sequence:
    while False:  # condition de boucle a remplacer
        if c == 'A':
            cur.avance()
        elif c == 'G':
            cur.gauche()
        elif c == 'D':
            cur.droite()


