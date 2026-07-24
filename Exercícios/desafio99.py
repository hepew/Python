from time import sleep
def maior(*valores):
    cont = maiorvalor = 0
    print('-='*30)
    print('Analizando os valores passados...')

    for c in valores:
        if cont == 0:
            maiorvalor = c
        else:
            if c > maiorvalor:
                maiorvalor = c
        cont+=1
        print(c,end=' ')
    print(f'Foram informados {len(valores)} valores ao todo.')
    print(f'O maior valor informado foi {maiorvalor}.')

maior(10, 36, 2, 1000, 60, 3, 66, 3, 7, 3, 8, 10, 30)
maior(10, 36, 200, 1, 60, 3, 66, 3, 7, 3, 8, 10, 30)
maior(10, 360, 2, 1, 60, 3, 66, 3, 7, 3, 8, 10, 30)
maior(100, 36, 2, 1, 60, 3, 66, 3, 7, 3, 8, 10, 30)
maior(1)
maior(1,2,3,4,5,6,7,8,9,10)
maior()