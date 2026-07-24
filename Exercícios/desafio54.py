from datetime import date
atual = date.today().year
maior = 0
menor = 0

print("Digite ano de nascimento")
for c in range(1,8):
    ano = int(input("#{}: ".format(c)))
    idade =  atual - ano

    if idade < 21:
        menor += 1
    else:
        maior += 1
print("Maior {}".format(maior))
print("Menor {}".format(menor))