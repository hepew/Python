peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

imc = peso / (altura **2)

print("Seu IMC: \033[36m{:.1f}".format(imc))
print("\033[35m", end='')
if imc < 18.5:
    print("Abaixo do peso")
elif 18.5 <= imc < 25: #imc maior que 18.5 e menor que 25
    print("Peso ideal")
elif 25 <= imc < 30:
    print("Sobrepeso")
elif 30 <= imc < 40:
    print("Obesidade")
elif imc >= 40:
    print("Obesidade mórbida")