"""
Listes chaînées / Linked lists
"""


class Cellule:
    """
    Classe des cellules pour les listes chaînées.
    Chaque cellule contient deux champs:
    * valeur: stocke l'élément
    * suivant: référence vers la prochaine cellule (ou None)
    """

    def __init__(self, val):
        self.valeur = val
        self.suivant = None

    def libere(self):
        self.valeur = '_'

    def __str__(self):
        return "Cellule: {}, suivant : {}".format(self.valeur, self.suivant)


class Sequence:
    """
    Implantation d'une séquence à base de listes chaînées.
    À l'initialisation, la séquence est vide.

    Contient un seul champ:
    * tete: référence sur la première cellule de la liste
      (ou None si la liste est vide)
    """

    def __init__(self):
        self.tete = None


    """
    Remplit la liste chainee a partir d'une liste python
    """
    def from_list(self, l):
        self.tete =None
        cel = self.tete
        prec = None
        for e in l:
            if prec is None:
                self.tete = Cellule(e)
                prec = self.tete
            else:
                cel = Cellule(e)
                prec.suivant = cel
                prec = cel

    def __str__(self):
        return "tete: {}".format(self.tete)

    def afficher(self):
        cel = self.tete
        while cel is not None:
            print(cel.valeur, end=" -> ")
            cel = cel.suivant
        print("None")

    def contient(self, valeur):
        cel = self.tete
        while cel is not None:
            if (cel.valeur == valeur):
                return True
            cel = cel.suivant
        return False

    def taille(self):
        cel = self.tete
        l = 0
        while cel is not None:
            l += 1
            cel = cel.suivant
        return l
