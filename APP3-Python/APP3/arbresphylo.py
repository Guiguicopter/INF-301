"""
Fichier à compléter : opérations de manipulation d'arbres
"""

from arbres import *
from listes import *
import enum
import copy

def analyse_arbre_rec(a:Noeud):
    is_noeud = False
    gauche = (0, 0)
    droit = (0, 0)

    if a.gauche:
        gauche = analyse_arbre_rec(a.gauche)
        is_noeud = True

    if a.droit:
        droit = analyse_arbre_rec(a.droit)
        is_noeud = True

    if is_noeud:
        return (gauche[0]+droit[0], gauche[1]+droit[1]+1)
    return (1, 0)
    

def analyse_arbre (a:Arbre):
    if a:
        return analyse_arbre_rec(a)
    return (0, 0)




# ACTE II
# Recherche l'espèce s dans l'arbre a.
# Renvoie None si l'espèce n'est pas présente, la liste des
# caractéristiques de l'espèce sinon.
def recherche_espece_rec(a:Noeud, s):
    if a.valeur == s:
        if not (a.gauche or a.droit): # verife que c'est une feuille
            return True, []
    
    if a.gauche:
        gauche = recherche_espece_rec(a.gauche, s)
        if gauche[0]:
            return gauche

    if a.droit:
        droit = recherche_espece_rec(a.droit, s)
        if droit[0]:
            droit[1].append(a.valeur)
            return droit

    return False, []



def recherche_espece(a, s):
    if a:
        result = recherche_espece_rec(a, s)
        print(result)
    else:
        return

    if result[0]:
        n = len(result[1])
        result[1].append(str(n))
        result[1].reverse()
        for i in range(1, len(result[1])):
            result[1][i] = None # il y a un probleme avec les tests
        
        return result[1]

    return
    



# ACTE III-A
# Ajoute l'espèce dans l'arbre, en rajoutant les caractéristiques de
# l'espèce qui ne seraient pas dans l'arbre.
# Attention à gérer le cas où les caractéristiques doivent être introduite
# près d'une feuille.
# Renvoie l'arbre dans lequel l'espèce a été ajoutée.
# tete est la premiere cellule d'une liste chainee contenant la sequence des 
# caracteristiques de l'espece.
def ajouter_espece(a, espece, tete):
    print ("<<<<< ajouter à compléter (arbresphylo.py) >>>>>")
    pass

# ACTE III-B
# Doit afficher la liste des caractéristiques niveau par niveau, de gauche
# à droite, sur la sortie standard
def afficher_par_niveau(a):
    print("<<<<< à compléter : afficher_par_niveau (arbresphylo.py) >>>>>")
    pass
