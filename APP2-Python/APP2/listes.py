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
        self.queue = None


    def ajoute_debut(self, cel:Cellule):
        if self.tete:
            cel.suivant = self.tete
        self.tete = cel
        if not self.queue:
            self.queue = self.tete


    def ajoute_fin(self, cel : Cellule):
        if self.queue:
            self.queue.suivant = cel
        self.queue = cel
        if not self.tete:
            self.tete = self.queue


class Pile:
    def __init__(self):
        self.tete : Cellule = None

    def add(self):
        if self.tete and self.tete.suivant:
            self.tete.valeur = self.tete.suivant.valeur + self.tete.valeur
            self.tete.suivant = self.tete.suivant.suivant
    
    def sub(self):
        if self.tete and self.tete.suivant:
            self.tete.valeur = self.tete.suivant.valeur - self.tete.valeur
            self.tete.suivant = self.tete.suivant.suivant
    
    def mult(self):
        if self.tete and self.tete.suivant:
            self.tete.valeur = self.tete.suivant.valeur * self.tete.valeur
            self.tete.suivant = self.tete.suivant.suivant




def affiche (seq):
    """
    Prend en argument un programme Curiosity sous forme de sequence et l'affiche
    à l'écran.
    Utile pour pouvoir suivre ce que fait l'interpréteur pour pouvoir débugguer.
    """
    cel = seq.tete
    while cel:
        print(f"{cel.valeur} -> ", end='')
        cel = cel.suivant
    print("None")



def conversion (texte):
    """
    Convertit le programme donne sous forme de texte en une sequence.
    """
    seq = Sequence()
    cel = Cellule()
    for i in texte:
        cel.valeur = i
        seq.ajoute_fin(cel)
        cel = Cellule()

    return seq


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

