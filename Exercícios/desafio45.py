from random import randint
from time import sleep
print('''Suas opções:
< 0 > PEDRA
< 1 > PAPEL
< 2 > TESOURA''')
jogador = int(input("Qual é a sua jogada? "))

if jogador > 2:
    print("\033[31mERRO, TENTE NOVAMENTE.")
else:
    itens = ('Pedra', 'Papel', 'Tesoura')
    computador = randint(0,2)

    print("\033[35m", end = '')
    print("JÔ")
    sleep(1)
    print("KEN")
    sleep(1)
    print("PÔ")
    sleep(1)
    print("\033[m", end='')

    print("-="*13)
    print("Computador jogou \033[36m{}\033[m".format(itens[computador]))
    print("Jogador jogou \033[36m{}\033[m".format(itens[jogador]))
    print("-="*13)

    print("RESULTADO: ",end='')
    if computador == 0: #Pedra
        if jogador == 0: #Pedra
            print("\033[33m", end='')
            print("EMPATE")
        elif jogador == 1: #Papel
            print("\033[32m", end='')
            print("JOGADOR VENCE")
        elif jogador == 2: #Tesoura
           print("\033[31m", end='')
           print("COMPUTADOR VENCE")
        else:
            print("\033[35m", end='')
            print("JOGADA INVÁLIDA")

    elif computador == 1: #Papel
        if jogador == 1: #Papel
            print("\033[33m", end='')
            print("EMPATE")
        elif jogador == 0: #Pedra
            print("\033[32m", end='')
            print("COMPUTADOR VENCE")
        elif jogador == 2: #Tesoura
            print("\033[31m", end='')
            print("JOGADOR VENCE")
        else:
            print("\033[35m", end='')
            print("JOGADA INVÁLIDA")

    elif computador == 2: #Tesoura
        if jogador == 2: #Tesoura
            print("\033[33m", end='')
            print("EMPATE")
        elif jogador == 0: #Pedra
            print("\033[31m", end='')
            print("JOGADOR VENCE")
        elif jogador == 1: #Papel
            print("\033[32m", end='')
            print("COMPUTADOR VENCE")
        else:
            print("\033[35m", end='')
            print("JOGADA INVÁLIDA")