maior = 0
menor = 0
print("Digite seu peso(KG)")
for c in range(1, 6):
    peso = float(input("#{}: ".format(c)))
    if c == 1:
        maior = peso
        menor = peso
    else:
        if maior < peso:
           maior = peso

        if peso < menor:
            menor = peso
print("O mais pesado tem {}Kg".format(maior))
print("O mais leve tem {}Kg".format(menor))
