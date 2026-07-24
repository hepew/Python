from time import sleep
def pyHelp(com):

    print('\033[7;37;40m',end='')
    help(com)
    print('\033[m',end='')

def mensagem(msg, cor):
    print(cor,end='')
    print('~'*len(msg))
    print(msg)
    print('~'*len(msg))
    print('\033[m',end='')


while True:
    mensagem("SISTEMA DE AJUDA PyHELP", '\033[30;42m')
    func = str(input("Função ou Biblioteca > "))
    if func.lower() == 'fim':
        mensagem('ATÉ LOGO!', '\033[30;41m')
        break
    else:
        mensagem(f"Acessando o manual do comando '{func}'", '\033[30;44m')
        sleep(1)
        pyHelp(func)
