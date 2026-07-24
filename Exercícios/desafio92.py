from datetime import date
ano = date.today().year

dados = {}
dados["nome"] = str(input("Nome: "))
nascimento = int(input("Ano de nascimento: "))
dados["idade"] = ano - nascimento
dados["ctps"] = int(input("Carteira de Trabalho (0 não tem): "))

if dados["ctps"] != 0:
    dados["contratação"] = int(input("Ano de contratação: "))
    dados["salario"] = float(input("Salário: "))
    dados["aposentadoria"] = (dados["contratação"] - nascimento ) + 35
print("-="*20)
for x, y in dados.items():
    print(f"{x} tem o valor {y}")