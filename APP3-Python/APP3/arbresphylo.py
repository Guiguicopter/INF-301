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
        result[1].reverse()
        print("Result : ", result)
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
# ===========================================================================================================================

def liste_caracs_espece_rec(a:Noeud, s):
    if a.valeur == s and not a.gauche and not a.droit:
        return True, []
    
    if a.gauche:
        gauche = liste_caracs_espece_rec(a.gauche, s)
        if gauche[0]:
            gauche[1].append(False)
            return gauche

    if a.droit:
        droit = liste_caracs_espece_rec(a.droit, s)
        if droit[0]:
            droit[1].append(True)
            return droit

    return False, []



def liste_caracs_espece(a, s):
    if a:
        result = liste_caracs_espece_rec(a, s)
    else:
        return
    
    if result[0]:
        result[1].reverse()
        # print("Result : ", result)
        return result[1]

    return


def carac_commun(a : Arbre, especes : Sequence):
    if not especes.tete:
        print("especes est vide")
        return False
    
    cel = especes.tete
    liste_carac = liste_caracs_espece(a, cel.valeur)

    commun = liste_carac
    cel = cel.suivant

    while cel and commun!=[]:
        # print(commun)
    
        liste_carac = liste_caracs_espece(a, cel.valeur)
        i=0
        while i < min(len(commun), len(liste_carac)) and commun[i] == liste_carac[i]:
            i+=1
        
        commun = commun[:i]
        cel = cel.suivant
    return commun



def obtenir_sous_arbre(a:Arbre, caracs:Cellule)->Arbre:
    if caracs == None:
        return a
    
    if caracs.valeur:
        return obtenir_sous_arbre(a.droit, caracs.suivant)
    
    return obtenir_sous_arbre(a.gauche, caracs.suivant)


def obtenir_noeud_insertion(a:Arbre, caracs:Cellule, taille):
    if caracs == None:
        return a

    if taille == analyse_arbre(a)[0]:
        return a
    
    if caracs.valeur:
        return obtenir_noeud_insertion(a.droit, caracs.suivant, taille)
    
    return obtenir_noeud_insertion(a.gauche, caracs.suivant, taille)



def ajouter_carac(a : Arbre, carac, especes : Sequence):
    # print("Ajout : ", carac)
    # especes.afficher()
    affiche_arbre(a, "acte4D")

    commun = carac_commun(a, especes)
    # print(commun)

    if commun == False:
        return a, False

    seq_commun = Sequence()
    seq_commun.from_list(commun)
    # seq_commun.afficher()

    if seq_commun:
        sous_arbre = obtenir_sous_arbre(a, seq_commun.tete)


    if analyse_arbre(sous_arbre)[0] == especes.taille():
        noeud_insertion = obtenir_noeud_insertion(a, seq_commun.tete, especes.taille())
        tmp = Arbre(noeud_insertion.valeur)
        tmp.gauche = noeud_insertion.gauche
        tmp.droit = noeud_insertion.droit
        noeud_insertion.droit = tmp
        noeud_insertion.gauche = None
        noeud_insertion.valeur = carac
        affiche_arbre(noeud_insertion, "sous_arbre")
        affiche_arbre(a, "acte4F")
        return a, True

    else:
        possible = False
        print(f"Ne peut ajouter {carac}: ne forme pas un sous-arbre.")
        affiche_arbre(a, "acte4F")
        return a, False