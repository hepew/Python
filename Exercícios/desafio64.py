soma = contador = n = 0
while n != 999:
    n = int(input("Digite um número [999 para parar]: "))
    if n == 999:
        break
    soma += n
    contador += 1
print("Você digitou {} números e a soma deles é {}".format(contador, soma))