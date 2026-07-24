contas = [["Jegue" "03", 9990],["Cloe","01", 150],["Pepe","02", 99999]] #ADM
dadosTemp = []
contaAtual = []
print(contas)
res = -1

while True: #Principal
    while res != 1 and res != 2 and res != 0:
        print("{:-^30}".format("PERES BANK"))
        print("""(1) Criar conta
(2) Entrar em uma conta
(0) Sair""")
        res = int(input("@: "))
        if res != 1 and res != 2:
            print("ERRO, tente novamente\n")

    if res == 0:
        break
    if res == 1:
        senha ="b"
        csenha ="a"

        while senha != csenha:
            titular = str(input("Nome do titular: ")).strip(); senha = str(input("Senha: ")).strip(); csenha = str(input("Confirmar senha: ")).strip()

            if senha != csenha:
                print("ERRO, as senhas são diferentes.")
            else:
                dadosTemp.append(titular)
                dadosTemp.append(senha)
                saldo = 0
                dadosTemp.append(saldo)
                contas.append(dadosTemp[:])

                print(contas)
                dadosTemp.clear()
            break
    elif res == 2:
        while len(contaAtual) == 0:
            nomeT = str(input("Nome titular: ")).strip()
            senhaT = str(input("Senha: ")).strip()

            for c in contas:
                if c[0] == nomeT and c[1] == senhaT:
                    contaAtual.append(c)

            if len(contaAtual) == 0:
                print("Titular ou senha incorreta, tente novamente.")
            else:
                break

    print(f"""\nPERES BANK
    Bem vindo(a)
    (1) Informações da conta
    (2) Sacar
    (3) Depositar
    (0) Sair""")
    res = int(input("@: "))
    if res == 0:
        break
    elif res == 1:
        print("peppe")