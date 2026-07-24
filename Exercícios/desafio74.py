from random import randint

numeros = (randint(0,10), randint(0,10),
            randint(0,10), randint(0,10),
            randint(0,10))

print(f"Os valores sorteados são: ",end='')
for n in numeros:
    print(f"{n} ",end="")

print(f"\nO maior valor é {max(numeros)}")
print(f"O menor valor é {min(numeros)}")

"""
for n in range(0, len(numeros)):
    if n == 0:
        maior = numeros[0]
        menor = numeros[0]

    if numeros[n] > maior:
        maior = numeros[n]
    if numeros[n] < menor:
        menor = numeros[n]

print(f"\nO maior é {maior}")
print(f"O menor é {menor}")
"""
