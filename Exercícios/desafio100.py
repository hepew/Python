from random import randint
from time import sleep

def sorteando(numeros):#COMEÇA POR ESSE
    print(f'Sorteando os 5 valores da lista',end=' ')
    for c in range(0, 5):
        rod = randint(0, 10)
        valores.append(rod)
        print(rod, end=' ')
        sleep(.5)
    print("PRONTO!")
    somapares(numeros) #Chama o somapares()

def somapares(numeros): #Vai para esse
    soma = 0
    for c in valores:
        if c %2 == 0:
            soma += c
    print(f'Somando os valores pares de {valores},temos {soma}')

valores = []
sorteando(valores)