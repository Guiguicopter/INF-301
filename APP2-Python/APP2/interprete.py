from listes import *
from curiosity import *
import curiosity


def stop():
    input('Appuyer sur entrée pour continuer...')

def interprete (cur, prog, debug=False):


    if debug:
        stop()


    pile = Sequence()
    cel = prog.tete
    while cel:
        c = cel.valeur

        if '0' <= c and c <= '9':
            c = int(c)
            celp = Cellule()
            celp.valeur = c
            pile.ajoute_debut(celp)

        elif c == '+':
            pile.tete.valeur = pile.tete.suivant.valeur + pile.tete.valeur
            pile.tete.suivant = pile.tete.suivant.suivant 

        elif c == '-':
            pile.tete.valeur = pile.tete.suivant.valeur - pile.tete.valeur
            pile.tete.suivant = pile.tete.suivant.suivant 
        
        elif c == '*':
            pile.tete.valeur = pile.tete.suivant.valeur * pile.tete.valeur
            pile.tete.suivant = pile.tete.suivant.suivant 

        affiche(pile)
        cel = cel.suivant


    if debug:
        print ("Programme: ",end='')
        affiche (prog)

    if debug:
        stop()

    cel = prog.tete

    # pour les commandes de prog lues en sequence:
    while cel:  # condition de boucle a remplacer
        c = cel.valeur
        if c == 'A':
            cur.avance()
        elif c == 'G':
            cur.gauche()
        elif c == 'D':
            cur.droite()
        cel = cel.suivant


