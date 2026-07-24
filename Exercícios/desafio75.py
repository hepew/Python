numeros = (int(input("Digite um número: ")),
           int(input("Digite outro número: ")),
           int(input("Digite mais um número: ")),
           int(input("Digite o último número: ")))

print(f"\nVocê digitou os valores ",end="")
for n in range(0, len(numeros)):
    print(numeros[n], end=' ')

if numeros.count(9) == 0:
    print("\nO valor 9 apareceu nenhuma vez.")
else:
    print(f"\nO valor 9 apareceu {numeros.count(9)} vezes.")

if numeros.count(3) >= 1:
    print(f"O valor 3 apareceu na {numeros.index(3)+1}ª posição.")
else:
    print(f"O valor 3 não foi digitado em nenhuma posição.")

print("Os valores pares digitados foram",end=' ')
for n in numeros:
    if n %2 == 0:
        print(n, end=' ')