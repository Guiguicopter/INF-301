# aaaaaaaaaaa

verger = []

while True:    
    try:
        x = input()
    except EOFError:
        break

    ligne = []

    for i in x:
        if i == '.':
            ligne.append(0)
        elif i == '#':
            ligne.append(1)

    verger.append(ligne)



hauteur = len(verger)
largeur = len(verger[0])
print("Hauteur", hauteur)
print("largeur", largeur)



def compte_carrees_tournees(y, x):
    if not verger[y][x]:
        # print("arbre manquant")
        return 0
    
    if y == hauteur-1 or x == largeur-1:
        return 0

    compte = 0
    distance_max = max(min(hauteur-y, x), min(hauteur-y, largeur-x))




for i in range(hauteur):
    for j in range(largeur):
        if verger[i][j]:
            pass
    print('\n')