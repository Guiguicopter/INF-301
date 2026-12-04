"""
Listes chaînées / Linked lists
"""


class Cellule:
    """
    Classe des cellules pour les listes chaînées.
    Chaque cellule contient deux champs:
    * valeur: stocke l'élément
    * suivant: référence vers la prochaine cellule (ou None)

    On crée une nouvelle cellule en appelant
    - Cellule()   => valeur à modifier soi-même ensuite
    """

    def __init__(self):
        self.valeur = None
        self.suivant = None

    def libere(self):
        # Pas une réelle suppression, on change la valeur
        # pour différencier la cellule.
        self.valeur = '_'


class Sequence:
    """
    Implantation d'une séquence à base de listes chaînées.
    À l'initialisation, une chaîne de caractère est donnée.

    Contient un seul champ:
    * tete: référence sur la première cellule de la liste
      (ou None si la liste est vide)
    """

    def __init__(self):
        self.tete = None


def affiche (seq):
    """
    Prend en argument un programme Curiosity sous forme de sequence et l'affiche
    à l'écran.
    Utile pour pouvoir suivre ce que fait l'interpréteur pour pouvoir débugguer.

    !!! A FAIRE !!!

    Cette fonction doit afficher une Sequence.

    """
    print ("\n>>>>>>>>>>> A Faire : listes.py/affiche() <<<<<<<<<<<<<<<<\n");


    pass


def conversion (texte):
    """
    Convertit le programme donne sous forme de texte en une sequence.

    !!! A FAIRE !!!

    Cette fonction doit renvoyer une Sequence.

    """

    print ("\n>>>>>>>>>>> A Faire : listes.py/conversion() <<<<<<<<<<<<<<<<\n");



    return None


testtext =     \
"{ 0M          \
  { G 0P }     \
  { D 1P }     \
  ? A          \
}              \
{ XC 32R !C! } \
C!"


## Décommentez pour tester
##  test_seq = conversion (testtext)
##  affiche (test_seq)

