maiorI = homensC = mulheresM = 0
while True:
    print("-"*30)
    print("CADASTRE UMA PESSOA")
    print("-"*30)

    idade = int(input("Idade: "))
    if idade >= 18: #Validador de maiorIdade
        maiorI += 1

    sexo = " "
    while sexo not in "MF": #Repetição 1
        sexo = str(input("Sexo [M/F]: ")).strip().upper()[0]

    if sexo == "M": #Validador de Homens
        homensC += 1

    if idade < 20 and sexo == "F": #Validade de mulheres menores de 20 anos
        mulheresM += 1

    continuar = " "
    while continuar not in "SN": #Repetição 2
        continuar = str(input("Quer continuar [S/N]? ")).strip().upper()[0]
    if continuar == "N":
        break
print(f"Total de pessoas com mais de 18 anos {maiorI}")
print(f"Ao todo temos {homensC} homens cadastrados")
print(f"E temos {mulheresM} mulheres com menos de 20 anos")