valores=[]
valPar=[]
valImpar=[]

while True:
    valor = int(input("Digite um número: "))
    valores.append(valor)
    if valor %2 == 0:
        valPar.append(valor)
    else:
        valImpar.append(valor)
    opcao = " "
    while opcao not in "SN":
        opcao = str(input("Quer continuar? [S/N]: ")).strip().upper()
        if opcao not in "SN":
            print("ERRO, ",end="")
    if opcao == "N":
        break
print("-="*20)
print(f"A lista completa é {valores}")
print(f"A lista de pares é {valPar}")
print(f"A lista de ímpares é {valImpar}")