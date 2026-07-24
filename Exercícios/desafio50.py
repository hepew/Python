print("SOMA DE PARES")
soma = 0
contador = 0
for c in range(0, 6): #Ou 1, 7 (Repetir de 1 a 6)
    n = int(input("#{}: ".format(c+1)))
    if n % 2 == 0:
        soma += n
        contador +=1
print("Você informou {} números PARES e a soma foi de {}".format(contador,soma))