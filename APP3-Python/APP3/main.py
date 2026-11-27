#!/usr/bin/env python3

from arbres import *
from arbresphylo import *
import sys


# Arguments en dur sous l'éditeur Idle
if 'idlelib.rpc' in sys.modules:
    sys.argv.append ('tests/arbre-simple.test')

def help():
    print ("Usage: ", sys.argv[0], " [-d] <file>")
    print ()
    print ("Options:")
    print ("\t-d\tmode debug")
    exit(1)

if len(sys.argv) < 2:
    help()

debug = False
nomfichier = None

arg = 1
while arg < len(sys.argv):
    if sys.argv[arg] == '-h':
        help()

    elif sys.argv[arg] == '-d':
        debug = True

    else:
        nomfichier = sys.argv[arg]

    arg += 1

if nomfichier == None:
    help()
    exit(1)

if debug:
    print("Ouverture du fichier " + nomfichier)

f = open(nomfichier, 'r')

# Lecture d'un arbre dans le fichier

mon_arbre = lire_arbre(f)

# Affichage de l'arbre

affiche_arbre(mon_arbre)

(nb_especes, nb_caract) = analyse_arbre (mon_arbre)

print ("Nombres d'espèces :", nb_especes)
print ("Nombres de caractéristiques :", nb_caract)

# À compléter pour la suite de l'APP

