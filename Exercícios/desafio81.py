valores=[]

while True:
    valor = int(input("Digite um valor: "))
    valores.append(valor)

    #Verificador
    opcao = " "
    while opcao not in "SN":
        opcao = str(input("Quer continuar? [S/N]: ")).strip().upper()
        if opcao not in "SN":
            print("ERRO, ",end="")
    if opcao == "N":
        break

print("-="*20)
print(f"Você digitou {len(valores)} elementos.")

valores.sort(reverse=True)
print(f"Os valores em ordem decrescente são {valores}")

if 5 in valores:
    print("O valor 5 faz parte da lista!")
else:
    print("O valor 5 não faz parte da lista.")
