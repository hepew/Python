"""
dados = [["Pepe", 10203, 333], ["Joca", 505020, 123], ["Cloe", 102030, 456]]
print("N. Nome  Média")
for c, v in enumerate(dados):
    print(f"{c}, {v[0]}, {v[1]}")
cural = [{'nome': 'pepe', 'gols': [9, 5, 4], 'total': 18}, {'nome': 'x', 'gols': [6, 76], 'total': 82}, {'nome': 'z', 'gols': [5, 66, 7], 'total': 78}]
"""
dados = []
soma = 0

pessoa = {}
pessoa["nome"] = 'Henry'
pessoa["sexo"] = 'M'
pessoa["idade"] = 40

dados.append(pessoa.copy())
del pessoa
print(dados)

for e in dados:
    for x, y in e.items():
        print(end='')
        print(f"{x} = {y}",end=" ")
