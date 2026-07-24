matriz = [[0,0,0], [0,0,0], [0,0,0]]
somaP = somaTc = maior = 0

for c in range(0,3):
    for l in range(0,3):
        matriz[c][l] = int(input(f"Digite um valor para [{c}, {l}]: "))

for c in range(0,3):
    for l in range(0,3):
        print(f"[{matriz[c][l]:^3}]", end=" ")
        if matriz[c][l] %2 == 0:
            somaP += matriz[c][l]
    print()

for l in range(0,3):
    somaTc += matriz[l][2]
for l in range(0,3):
    if l == 0 or matriz[1][l] > maior:
        maior = matriz[1][l]

print(f"A soma de todos os valores pares digitados é {somaP}")
print(f"A soma dos valores digitados da terceira coluna é {somaTc}")
print(f"O maior valor da segunda linha é {maior}")