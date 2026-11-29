import math

n = int(input("Quantos pontos serão lidos? "))

pontos = [() * n for i in range(n)]

for i in range(n):
    coord = tuple(input("Digite as coordenadas: ").split(", "))
    pontos[i] = coord

combinacoes = maiorDist = mediaDist = 0
menorDist = 10 ** 10

for i in range(n):

    pontoA = pontos[i]
    xA = float(pontoA[0])
    yA = float(pontoA[1])
    
    for j in range(i+1, n):

        combinacoes += 1
        pontoB = pontos[j]
        xB = float(pontoB[0])
        yB = float(pontoB[1])

        distancia = math.sqrt((xB - xA) ** 2 + (yB - yA) ** 2)

        if distancia > maiorDist:
            maiorDist = distancia
            pontos_maior = (pontoA, pontoB)
        if distancia < menorDist:
            menorDist = distancia
            pontos_menor = (pontoA, pontoB)

        mediaDist += distancia

mediaDist = mediaDist / combinacoes

print(f"A maior distância foi de {maiorDist} cm, entre os pontos {pontos_maior}")
print(f"A menor distância foi de {menorDist} cm, entre os pontos {pontos_menor}")
print(f"A média entre as distâncias é {mediaDist} cm!")