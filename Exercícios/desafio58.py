from random import randint
from time import sleep
contador = 0
print("Adivinhe o número de 1 a 10!")
escolha = randint(1,10)

while escolha:
    jogador = int(input("Número: "))
    contador += 1
    if jogador < 0 or jogador > 10:
        print("ERRO, tente novamente.")
    elif escolha > jogador:
        print("\033[36mMais... Tente mais uma vez.\033[m")
    elif escolha < jogador:
        print("\033[35mMenos... Tente mais uma vez.\033[m")
    elif escolha == jogador:
        print("\033[32mVocê acertou o número!\033[m")
        print("Foram \033[33m{}\033[m tentativas".format(contador))
        break