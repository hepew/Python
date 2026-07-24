jogadores = []
dados = {}
while True:
    dados.clear()
    dados["nome"] = str(input("Nome do jogador: ")).strip()
    partidas = int(input(f"Quantas partidas {dados["nome"]} jogou? "))

    if partidas > 0:
        dados['gols'] = []
        for c in range(0, partidas):
            gol = int(input(f"  Quantos gols na partida {c}? "))
            dados["gols"].append(gol)
    else:
        dados['gols'] = [0]

    dados['total'] = sum(dados['gols'])
    jogadores.append(dados.copy())


    while True:
        cont = str(input("Quer continuar? [S/N] ")).strip().upper()[0]
        if cont in "SN":
            break
        else:
            print("Erro, ", end="")
    if cont == "N":
        break

print("-"*30)
print('cod', end=' ')
for i in dados.keys():
    print(f'{i:<15}', end='')
print()
print("-"*40)
for k, v in enumerate(jogadores):
    print(f"{k:>3} ",end='')
    for d in v.values():
        print(f"{str(d):<15}", end=" ")
    print()
print("-"*40)

while True:
    busca = int(input("Mostar dados de qual jogador? "))
    if busca == 999:
        break
    if busca >= len(jogadores):
        print(f"ERRO! Não existe jogador com código {busca}! Tente novamente")
    else:
        print(f"-- Levantamento do jogador {jogadores[busca]["nome"]}")
        for k, v in enumerate(jogadores[busca]["gols"]):
            print(f"No jogo {k} fez {v} gols.")
print("<< Volte sempre! >>")
