def voto(ano):
    from datetime import date
    atual = date.today().year
    idade = atual - ano

    print(f'com {idade} anos: ',end='')
    if idade < 16:
        print('NÃO VOTA')
    elif 16 <= idade < 18 or idade > 65:
        print('VOTO OPCIONAL')
    else:
        print('VOTO OBRIGATÓRIO')

nasc = int(input("Em que ano você nasceu? "))
voto(nasc)