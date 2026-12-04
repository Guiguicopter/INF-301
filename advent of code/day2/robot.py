distance_totale = 0
distance_relative = 0
position = 'r'

sequence = {'r' : 0, 'o': 1, 'y':2, 'g':3, 'b':4, 'v':5}
code = input()

print("Code : ", code)

for i in code:
    distance_relative = (sequence[i] - sequence[position]) % 6

    if distance_relative == 0:
        distance_relative = 6

    # print("Relative", distance_relative, position, i)

    distance_totale += distance_relative
    position = i

print("Distance Totale :", distance_totale)