def leiaint(perg):
    while True:
        p = str(input(perg))
        if p.isnumeric():
            return int(p)
        else:
            print('\033[31mERRO! Digite um número inteiro válido.\033[m')

n = leiaint('Digite um número: ')
print(f'Você acabou de digitar o número {n}')