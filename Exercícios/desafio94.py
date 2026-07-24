dados = []
sIdade = mIdade = 0
while True:
    pessoa = {}
    pessoa["nome"] = str(input("Nome: ")).strip()

    #Verificação Sexo
    while True:
        pessoa["sexo"] = str(input("Sexo[M/F]: ")).strip().upper()[0] #Pega a primeira letra
        if pessoa['sexo'] not in 'MF':
            print("ERRO! Por favor, digite apenas M ou F.")
        else:
            break
    pessoa["idade"] = int(input("Idade: "))

    sIdade += pessoa["idade"]

    dados.append(pessoa.copy())
    del pessoa

    #Verificação continuar
    while True:
        cont = str(input("Quer continuar[S/N]? ")).strip().upper()[0]
        if cont in "SN":
            break
            print("-="*20)
        else:
            print("ERRO! ", end='')
    if cont == "N":
        break

print("-="*20)
print(f"A) O grupo tem {len(dados)} pessoas cadastradas.")

mIdade = (sIdade / len(dados))
print(f"B) A média de idade é de {mIdade:2.2f} anos")

print("C) As mulheres cadastradas foram: ",end="")
for c in dados:
    if c["sexo"] == "F":
        print(c["nome"], end=" ")

print("\nD) Lista das pessoas que estão acima da média:")
for c in dados:
    if c["idade"] >= mIdade:
        for x, y in c.items():
            print(end="")
            print(f"  {x} = {y};", end=" ")
        print()
print("<< ENCERRADO >>")