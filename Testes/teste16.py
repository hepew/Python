print('\033[0;31;43mHello, World!\033[m')
print("Os valores são \033[32m{}\033[m e \033[31m{}\033[m".format(3,5))

nome = 'Henry'
print("Olá, bom te conhecer, {}{}{}".format('\033[33m', nome, '\033[m'))

cores = {
        'azul':'\033[34m',
        'vermelho':'\033[31m',
        'amarelo':'\033[33m',
        'roxo':'\033[35m',
        'verde-água':'\033[36m'
         }
print("Olá, bom te conhecer, {}{}".format(cores['azul'], nome))