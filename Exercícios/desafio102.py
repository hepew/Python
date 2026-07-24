def fatorial(n, show=False):
    """
    -> Calcula o fatorial de um número.
    :param n: O número a ser calculado.
    :param show: (opcional) Mostrar ou não a conta;
    :return: O valor fatorial de um número n
    """
    from math import factorial
    fat = factorial(n)

    if show:
        for c in range(n, 0, -1):
            if c != 1:
                print(f'{c} x ',end='')
            else:
                print(f'{c} = {fat}')
    else:
        print(fat)

valor = int(input("Fatorial de: "))
mostra = str(input("Mostra a conta(S/N)? ")).strip().lower()[0]
if mostra == 'n':
    mostra = False
else: mostra = True

fatorial(valor, mostra)
#help(fatorial)