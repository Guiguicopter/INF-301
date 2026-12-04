distance_totale = 0
distance_relative = 0
position = 'r'

sequence = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
code = input()
lettres_code = {'r':0, 'o':0, 'y':0, 'g':0, 'b':0, 'v':0}

print("Code : ", code)

for i in code:
    lettres_code[i]+=1

nouveau_code = ""


for i in range(6):
    nouveau_code += position*lettres_code[position]

    match position:
        case 'r':
            position = 'v'
        case 'o':
            position = 'r'
        case 'y':
            position = 'o'
        case 'g':
            position = 'y'
        case 'b':
            position = 'g'
        case 'v':
            position = 'b'

# print("nouveau code : ", nouveau_code)
print("Compte code", lettres_code)
code = nouveau_code
position = 'r'

for i in code:
    distance_relative = (sequence[i] - sequence[position]) % 6

    if distance_relative == 0:
        distance_relative = 6

    # print("Relative", distance_relative, position, i)

    distance_totale += distance_relative
    position = i

print("Distance Totale :", distance_totale)