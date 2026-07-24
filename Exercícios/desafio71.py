print("="*40)
print("{:^40}".format("PERES BANK"))
print("="*40)
soma = 0
valor = int(input("Que valor você quer sacar? R$"))

total = valor
Mcedula = 50
contador = 0
while True:
    if total >= Mcedula: #Se o valor for maior ou igual a cédula (50)
        total -= Mcedula #Vai subtrair
        contador +=1 #Enquanto o contador esta contando cada vez que subtrai por (50)
    else:
        if contador > 0: #Para não ter 0 cedulas no print
            print(f"Total de {contador} cédulas de R${Mcedula}")
        if Mcedula == 50: #Enquanto não der para subtrair com o número da cédula
            Mcedula = 20 #Diminue com outra que dê para subtrair
        elif Mcedula == 20: #E assim por diante
            Mcedula = 10
        elif Mcedula == 10:
            Mcedula = 1
        contador = 0 #Reseta o contador para não acabar somando com outrar cédulas
        if total == 0: #Quando o valor ja subtraído -> Acaba o programa
            break
print("Volte sempre ao PERES BANK! Tenha um bom dia!")