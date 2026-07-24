from random import randint
print("MEGA SENA")
quantidade = int(input("Quantos jogos quer que eu sorteie? "))
print(f"SORTEANDO {quantidade} JOGOS")

valores = []
jogos = []
tot = 1

while tot <= quantidade:
    cont = 0
    while True:
        rod = randint(1,60)
        if rod not in valores:
            valores.append(rod)
            cont +=1
        if cont >= 6:
            break
    valores .sort()
    jogos.append(valores[:])
    valores.clear()
    tot+=1
print("SORTEANDO JOGOS")
for c, l in enumerate(jogos):
    print(f"jogo {c+1}: {l}")