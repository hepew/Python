dados = {}
dados["nome"] = str(input("Nome do jogador: ")).strip()
partidas = int(input(f"Quantas partidas {dados["nome"]} jogou? "))

if partidas > 0:
    dados["gols"] = []
    for c in range(0, partidas):
        gol = int(input(f"Quantos gols na partida {c}? "))
        dados["gols"].append(gol)
else:
    dados['gols'] = [0]

dados['total'] = sum(dados['gols'])
print("-="*20)
print(dados)
print("-="*20)

for x, y in dados.items():
    print(f"O campo {x} tem o valor {y}.")

print("-="*20)

print(f"O jogador {dados["nome"]} jogou {partidas} partidas.")
for c in range(0, partidas):
    print(f"    => Na partida {c}, fez {dados["gols"][c]} gols.")

print(f"Foi um total de {dados["total"]} gols.")
