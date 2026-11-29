dados = [[] * 2 for i in range(2)]

print("Digite os valores no formato [{F/M} {altura em cm}]")
for i in range(10):
    s, h = input("Digite o sexo (F/M) e a altura: ").split(" ")
    dados[0].append(s)
    dados[1].append(float(h))

maior_altura = menor_altura = dados[1][0]
sexo_maior = sexo_menor = dados[0][0]

for i in range(1, 10):
    if dados[1][i] > maior_altura:
        maior_altura = dados[1][i]
        sexo_maior = dados[0][i]
    elif dados[1][i] < menor_altura:
        menor_altura = dados[1][i]
        sexo_menor = dados[0][i]

mediaM = mediaF = totalM = totalF = 0


for i in range(10):

    if dados[0][i] == 'F':
        totalF += 1
        mediaF += dados[1][i]
    if dados[0][i] == 'M':
        totalM += 1
        mediaM += dados[1][i]

mediaM = mediaM / totalM
mediaF = mediaF / totalF

print(f"A maior altura é: {maior_altura / 100} cm pertencente a {sexo_maior}")
print(f"A menor altura é: {menor_altura / 100} cm pertencente a {sexo_menor}")
print(f"Media de altura masculina: {mediaM / 100:.2f} cm")
print(f"Media de altura feminina: {mediaF / 100:.2f} cm")
print(f"Total de homens: {totalM}, Total de mulheres: {totalF}")