continuar = True

frase = input("Digite uma frase: ")

if frase == '1':
        continuar = False

while continuar:
    dicionario = {}

    for caractere in frase:

            if caractere in dicionario:
                dicionario[caractere] += 1
            else:
                dicionario[caractere] = 1

    print(dicionario)

    frase = input("Digite uma frase: ")

    if frase == '1':
        continuar = False