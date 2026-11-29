import random

faces = [[] for i in range(6)]
n = int(input("Quantas vezes o dado deve ser rolado? "))

for i in range(n):
    resultado = random.randint(1, 6)

    if resultado == 1:
        faces[0].append(resultado)
    elif resultado == 2:
        faces[1].append(resultado)
    elif resultado == 3:
        faces[2].append(resultado)
    elif resultado == 4:
        faces[3].append(resultado)
    elif resultado == 5:
        faces[4].append(resultado)
    else:
        faces[5].append(resultado)

for i in range(6):
    print(f"A face {i + 1} caiu {len(faces[i]) / n * 100}% das vezes. ")