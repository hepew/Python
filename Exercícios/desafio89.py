dados = []
while True:
    nome = str(input("Nome: ")).strip()
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    media = (nota1 + nota2) /2
    dados.append([nome, [nota1, nota2], media])

    cont = " "
    while cont not in "SN":
        cont = str(input("Quer continuar? [S/N]: ")).strip().upper()
        if cont not in "SN":
            print("Erro, ", end="")

    if cont == "N":
        print(f"{"Nº":<4}{"NOME":<10}{"MEDIA":>7}")
        print("-=" * 10)
        for c, v in enumerate(dados): #C = Posição, V = dad
            print(f"{c:<4}{v[0]:<10}{v[2]:>7.1f}") #.1f (1 casa decimal)
        print("-=" * 10)

        mostra = -1
        while mostra != 999:
            mostra = int(input("Mostrar notas de qual aluno? (999 interrompe): "))
            for c, v in enumerate(dados):
                if mostra == c:
                    print(f"As notas de {v[0]} são: {v[1]}")
                    print("-=" * 10)
        if mostra == 999:
            break
print("Volte sempre!")
