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


def compter_carrees(y, x):
    if not verger[y][x]:
        # print("arbre manquant")
        return 0

    if y == hauteur-1 or x == largeur-1:
        # print("Y : ", y)
        # print("X : ", x)
        # print("Cas de bord")
        return 0

    distance = min(hauteur-y, largeur-x)
    compte = 0

    for d in range(1, distance):
        if verger[y+d][x] and verger[y][x+d] and verger[y+d][x+d]:
            compte += 1

    return compte

total = 0

for i in range(hauteur):
    for j in range(largeur):
        if verger[i][j]:
            total += compter_carrees(i, j)
            # print("compte : ", total)


print("total : ", total)
