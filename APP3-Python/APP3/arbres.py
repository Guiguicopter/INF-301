"""
Arbres binaires / Binary trees
"""

import re

class Noeud:
    """
    Classe des Noeuds binaires.
    Une structure représente un noeud dans un arbre binaire,
    et contient trois champs:
    * valeur: stocke la valeur ou l'étiquette du noeud
    * gauche: référence vers le fils gauche
    * droit : référence vers le fils droit
    """

    def __init__(self, val=None, g=None, d=None):
        """
        Constructeur : prend trois arguments optionnels
        * une valeur
        * le fils gauche du noeud construit
        * le fils droit du noeud construit
        """
        self.valeur = val
        self.gauche = g
        self.droit = d


def affiche_arbre_rec(a:Noeud, file):
    if a == None:
        return

    if a.gauche:
        file.write(f"{a.valeur} -> {a.gauche.valeur} [label = \"non\"]\n")
        affiche_arbre_rec(a.gauche, file)

    if a.droit:
        file.write(f"{a.valeur} -> {a.droit.valeur} [label = \"oui\"]\n")
        affiche_arbre_rec(a.droit, file)
    
    return




def affiche_arbre(a, name = None):
    if not name:
        name = "arbres"
    
    file = open(f"./output/{name}.dot", "w")
    file.write("digraph arbre {\n")
    affiche_arbre_rec(a, file)
    
    file.write("}")
    file.close()
    return




class Arbre(Noeud):
    """
    Classe des Arbres binaires. Identique aux nœuds
    """
    pass


def lire_arbre_rec(cl):
    """
    Prend en entrée une liste d'items et crée l'arbre binaire correspondant.
    """
    if cl == []: return None
    elif cl[0] == '(':
        cl.pop(0)
        if len(cl) == 0:
            raise RuntimeError("Error while reading binary tree: label expected")
        a = Arbre(cl.pop(0))
        # Read left tree
        a.gauche = lire_arbre_rec(cl)
        # Read right tree
        a.droit = lire_arbre_rec(cl)
        # Next element should be ')'
        if len(cl) == 0:
            raise RuntimeError("No element to pop from cl, ')' expected")
        elem = cl.pop(0)
        if elem != ')':
            print ("Current tree")
            affiche_arbre(a)
            print (cl)
            raise RuntimeError("Error while reading binary tree : ')' expected but found: '" + elem + "'")
        return a
    elif cl[0] == ')':
        # internal empty tree : '(a)' is a leaf, 'a' the value at root
        # with two empty sons. '(' and 'a' have already been read and
        # removed from cl. ')' will be removed after return from
        # current recusive call
        return None
    elif cl[0] == '/':
        # empty tree
        cl.pop(0)
        return None
    else:
        raise RuntimeError("Error while reading binary tree : '(', ')' or '/' expected")


def lire_arbre(f):
    """
    Lecture d'un arbre dans le fichier f.
    Utilise des expressions régulières ce qui n'est pas au programme de l'UE.
    """
    content = f.read()
    # Découpe la chaîne de caractères content en liste de chaînes
    # contenant '(', ')', '/' ou une séquence contigue de caractères
    # autres que les 3 caractères précédents. Les
    # espaces/tabulations/retours à la ligne servent de séparateurs
    # mais sont supprimés de la liste résultat.
    # clist = re.findall("[()/]|[^()/ \t\n]+", content)
    clist = re.findall("[()/]|[^()/ \t\n]+", content)
    return lire_arbre_rec(clist)


