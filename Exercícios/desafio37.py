numero = int(input("Digite um número: "))
print('''Escolha uma base de conversão:
[ 1 ] => Binário
[ 2 ] => Octal
[ 3 ] => Hexadecimal''')
escolha = int(input("R: "))

if escolha == 1:
    print("{} em binário é {}".format(numero, bin(numero)[2:])) #Ele tira os 2 primeiros dígitos
elif escolha == 2:
    print("{} em octal é {}".format(numero, oct(numero)[2:]))
elif escolha == 3:
    print("{} em hexadecimal é {}".format(numero, hex(numero)[2:]))
else:
    print("Erro, tente novamente.")