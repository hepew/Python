velocidade = float(input("Velocidade do carro(Km/h): "))

if velocidade > 80:
    print("Você foi multado!")
    custoadd = (velocidade - 80) * 7
    print("O custo total é de R${:.2f}".format(custoadd))
else: print("Você está dentro do limite.")