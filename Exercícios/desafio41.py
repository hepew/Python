from datetime import date
ano = int(input("Digite a idade do atleta: "))
idade = date.today().year - ano

print("Atleta tem \033[36m{} anos.\033[m".format(idade))
print("\033[35mO atleta é ", end='')
if idade <= 9:
    print("MIRIM")
elif idade <= 14:
    print("INFANTIL")
elif idade <= 19:
    print("JUNIOR")
elif idade <= 25:
    print("SENIOR")
else:
    print("MASTER")