from time import sleep
def lin():
    print('-='*30)

def contador(inicio, fim, passo):
    print('Contagem de 1 até 10 de 1 em 1')
    for c in range(1, 11):
        print(c, end=' ')
        sleep(.5)
    print("FIM!")
    lin()
    print('Contagem de 10 até 0, de 2 em 2')
    for c in range(10, -2, -2):
        print(c, end=' ')
        sleep(.5)
    print("FIM!")
    lin()

    print('Agora é sua vez de personalizar a contagem!')
    inicio = int(input("Início: "))
    fim = int(input("Fim: "))
    passo = int(input("Passo: "))

    lin()
    if passo == 0:
        passo = 1
    elif passo < 0:
        passo *= -1 #Muda o sinal
    print(f'Contagem de {inicio} até {fim} de {abs(passo)} em {abs(passo)}')

    if inicio < fim and passo > 0:
        for c in range(inicio, fim+1, passo):
            print(c, end=' ')
            sleep(.3)
        print('FIM!')
    elif inicio > fim and passo < 0:
        for c in range(inicio, fim-1, passo):
            print(c, end=' ')
            sleep(.3)
        print('FIM!')
    else:
        for c in range(inicio, fim-1, -passo):
            print(c, end=' ')
            sleep(.3)
        print('FIM!')

contador(inicio=0, fim=0, passo=0)