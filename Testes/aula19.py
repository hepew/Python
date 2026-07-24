"""
dados = {"nome": "Henry", "idade": 16}
print(dados)
dados["sexo"] = "M"

print(dados)
del dados["sexo"]

for k in dados.keys():
    print(f"{k}")
for k in dados.values():
    print(f"{k}")

conta = {
    "titular":" ",
    "senha":"",
    "saldo": 0
}

restaurante = {"comida": "Arroz doce", "nome":"Henry"}
restaurante["peso"] = 70
print(f"O {restaurante["nome"]} adorava comer {restaurante["comida"]}")

for k, v in restaurante.items():
    print(f"O {k} é {v}")

paises = []
lugar1 = {"nome": "Canada", "sigla": "CAD"}
lugar2 = {"nome": "Unidate Stades", "sigla": "USA"}
paises.append(lugar1)
paises.append(lugar2)

print(paises[0]["nome"])
print(paises[0]["sigla"])

print("-="*10)

for y in paises:
    print(f"Nome: {y["nome"]}")
    print(f"Sigla: {y["sigla"]}")
"""

paises = []
estados = {}
for c in range(0,3):
    estados["nome"] = str(input("Nome do estado: "))
    estados["sigla"] = str(input("Sigla: "))
    paises.append(estados.copy())

for e in paises:
    for a, b in e.items():
        print(f"O campo {a} tem valor {b}")