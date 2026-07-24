from random import randint
from time import sleep #Faz o computador parar por algum tempo

print("-*-"*25)
print("                      Tente adivinhar o número que vou pensar...")
print("-*-"*25)

maquina = randint(0,5)
numero = int(input("Adivinhe o número (0-5): "))

if numero < 0 or numero > 5:
    print("Número inválido.")
else:
    print("PROCESSANDO...")
    sleep(2) #Pausa por 3 segundos
    print('PARABÉNS! Você ganhou!'if numero == maquina else'VOCÊ PERDEU! Eu pensei em {}'.format(maquina))