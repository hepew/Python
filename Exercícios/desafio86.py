matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for l in range(0,3):
    for c in range(0,3):
        matriz[l][c] = int(input(f"Digite um valor para [{l}, {c}]"))

for l in range(0,3):
    for c in range(0,3):
        print(f"[{matriz[l][c]:^5}]", end="")
    print()

"""
numeros = []
matriz = []
for l in range(0,3):
    for c in range(0,3):
        valor = (int(input(f"Digite um valor para [{l}, {c}]: ")))
        numeros.append(valor)
    matriz.append(numeros[:])
    numeros.clear()

for n in matriz:
    for m in range(0,3):
        print(f"[{n[m]:^5}]",end="")
    print(end='\n')
"""
