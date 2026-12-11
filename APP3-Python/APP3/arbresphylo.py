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
        affiche_arbre(a)
        return analyse_arbre_rec(a)
    return (0, 0)





# ACTE II
# Recherche l'espèce s dans l'arbre a.
# Renvoie None si l'espèce n'est pas présente, la liste des
# caractéristiques de l'espèce sinon.
def recherche_espece_rec(a:Noeud, s):
    if a.valeur == s and not a.gauche and not a.droit:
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
    else:
        return
    
    if result[0]:
        print("Result : ", result)
        result[1].reverse()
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
def ajouter_espece_rec(a, espece, tete):
    if a is None :
        if tete is None :
            a = Noeud(espece)
            return a
        
        else :
            a = Noeud(tete.valeur)
            a.droit = ajouter_espece_rec(a.droit, espece, tete.suivant)
            return a
        
    elif a.droit is None and a.gauche is None :
        if tete is None :
            print ("Ne peut ajouter", espece, ": possède les mêmes caractéristiques que ", a.valeur)
            return a

        else :
            a.gauche = Noeud(a.valeur)
            a.valeur = tete.valeur
            a.droit = ajouter_espece_rec(a.droit,espece, tete.suivant)
            return a
        
    else :
        if tete is None :
            a.gauche = ajouter_espece_rec(a.gauche, espece, tete)
            return a

        else :
            if a.valeur == tete.valeur :
                a.droit = ajouter_espece_rec(a.droit, espece, tete.suivant)
                return a
            else :
                a.gauche = ajouter_espece_rec(a.gauche, espece, tete)
                return a

def ajouter_espece(a, espece, tete : Sequence):
    affiche_arbre(a, "./output/avant.dot")
    resultat = ajouter_espece_rec(a, espece, tete)
    affiche_arbre(a, "./output/apres.dot")
    return resultat


# ACTE III-B
# Doit afficher la liste des caractéristiques niveau par niveau, de gauche
# à droite, sur la sortie standard
def afficher_par_niveau(a):
    print("<<<<< à compléter : afficher_par_niveau (arbresphylo.py) >>>>>")
    pass


# ACTE IV
# =======

def dernier_carac_commun(a : Arbre, especes : Sequence):
    if not especes.tete:
        print("especes est vide")
        return []
    
    cel = especes.tete
    liste_carac = recherche_espece(a, cel.valeur)

    commun = liste_carac
    cel = cel.suivant

    while cel and commun!=[]:
        print(commun)
    
        liste_carac = recherche_espece(a, cel.valeur)
        i=0
        while commun[i] == liste_carac[i] and i < max(len(commun), len(liste_carac)):
            i+=1
        
        commun = commun[:i]
        cel = cel.suivant
    return commun


def transformer_liste_seq(liste):
    seq = Sequence()
    cel = seq.tete
    for i in liste:
        cel = Noeud(i)
        cel = cel.suivant
    return seq


def ajouter_carac(a : Arbre, carac, especes : Sequence):

    print(dernier_carac_commun(a, especes))

    return a, True