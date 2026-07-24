from time import sleep
n1 = int(input("Digite valor #1: "))
n2 = int(input("Digite valor #2: "))


opcao = -1
while opcao != 5:
    print('''    [1] Somar
    [2] Multiplicar
    [3] Maior
    [4] Novos números
    [5] Sair do programa''')
    opcao = int(input("R: "))

    if opcao == 1:
        print("A soma entre {} e {} é {}".format(n1, n2, n1+n2))
    elif opcao == 2:
        print("A multiplicação entre {} e {} é {}".format(n1, n2, n1*n2))
    elif opcao == 3:
        maior = n1
        if n2 > n1:
            maior = n2
        print("O maior é ente {} e {} é {}".format(n1, n2, maior))
    elif opcao == 4:
        n1 = int(input("Digite novo número #1: "))
        n2 = int(input("Digite novo número #2: "))
    elif opcao == 5:
        print("Saíndo...")
    else:
        print("Erro, tente novamente.")
    sleep(1)
    
print("\033[36mFim do programa. Volte sempre!")