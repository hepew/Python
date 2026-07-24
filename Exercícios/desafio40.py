nota1 = float(input("Digite nota #1: "))
nota2 = float(input("Digite nota #2: "))
media = (nota1 + nota2)/2

print("Sua média é \033[36m{}".format(media))
if media < 5:
    print("\033[31mReprovado!")
elif 7 > media >= 5: #A média está entre 6 e 5
    print("\033[35mRecuperação!")
elif 11 > media >= 7: #A média está entre 10 e 7
    print("\033[32mAprovado!")
else:
    print("\033[31mErro, tente novamente")