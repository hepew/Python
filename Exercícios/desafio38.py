numero1 = float(input("#1: "))
numero2 = float(input("#2: "))

if numero1 > numero2:
    print("O maior é {}".format(numero1))
elif numero2 > numero1:
    print("O maior é {}".format(numero2))
else:
    print("Não existe valor maior, os dois são iguais")