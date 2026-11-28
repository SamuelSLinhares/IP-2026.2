vetor1 = []
vetor2 = []
vetor3 = []

for i in range(1, 6):
    vetor1.append(input(f'Digite o elemento {i} do vetor 1: '))

for i in range(1, 6):
    vetor2.append(input(f'Digite o elemento {i} do vetor 2: '))

for i in range(5):
    vetor3.append(vetor1[i])
    vetor3.append(vetor2[i])

print(vetor3)