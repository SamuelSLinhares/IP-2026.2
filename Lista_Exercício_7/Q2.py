matriz = [[0] * 3 for i in range(3)]

for linha in range(3):
    for coluna in range(3):
        matriz[linha][coluna] = input(f"Digite o elemento {[linha]}{[coluna]} da matriz: ")

matriz_original = matriz

for i in range(3):
    matriz[1][i] = matriz_original[i][1]

for i in range(3):
    matriz[i][1] = matriz_original[1][i]

print(matriz)