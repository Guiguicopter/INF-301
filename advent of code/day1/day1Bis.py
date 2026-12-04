
nombres = {}

while True:    
    try:
        x = input()
    except EOFError:
        break

    try:
        nombres[x.strip()] += 1
    except KeyError:
        nombres[x.strip()] = 1
        

keyx, numx = "", float("inf")
keyy, numy = "", float("inf")
keyz, numz = "", float("inf")



for id in nombres.keys():
    if nombres[id] < numx:
        keyz, numz = keyy, numy
        keyy, numy = keyx, numx
        keyx, numx = id, nombres[id]
        
    elif nombres[id] < numy:
        keyz, numz = keyy, numy
        keyy, numy = id, nombres[id]
        
    elif nombres[id] < numz:
        keyz, numz = id, nombres[id]

print("Resultat : ", int(keyx)*int(keyy)*int(keyz))
