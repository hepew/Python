valores = []

while True:
    add = int(input("Digite um valor: "))

    if add not in valores: #se add não tiver em valores[]
        valores.append(add)
    else: #Se tiver, Não vai adicionar
        print("Valor duplicado! Não vou adicionar...")

    #Flag de verificação
    continuar = " "
    while continuar not in "SN":
        continuar = str(input("Quer continuar? [S/N] ")).strip().upper()
        if continuar not in "SN":
            print("ERRO,",end=" ")
    if continuar == "N":
        break
#Alinhamento dos números e mostrá-los
valores.sort()
print("Você digitou os valores",end=" ")
for n in valores:
    print(n, end=" ")

'''
#O tipo que fiz sozinho
add = int(input("Digite um valor: "))
    valores.append(add)
#Verificador (1)
    for v in valores:
        if valores.count(add) >= 2:
            valores.remove(add)
            break
        else:
            print("Valor adicionado com sucesso...")
            break
'''
