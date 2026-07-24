valores = []
maior = menor = 0

for v in range(0,5):
    valor = int(input(f"Digite um valor para a Posição {v}: "))
    valores.append(valor)
    if v == 0:
        maior = menor = valores[v]
    elif valores[v] > maior:
        maior = valores[v]
    elif valores[v] < menor:
        menor = valores[v]

print(f"Você digitou os valores {valores}")
print(f"O maior valor digitado foi {maior} nas posições", end=" ")
for i, v in enumerate(valores):
    if v == maior:
        print(f"{i}...", end=" ")
print()

print(f"O menor valor digitado foi {menor} nas posições", end=" ")
for i, v in enumerate(valores):
    if v == menor:
        print(f"{i}...",end=" ")
print()
