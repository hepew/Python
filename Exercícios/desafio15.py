dias = int(input("Quantos dias alugado?: "))
km = float(input("Quantos Km rodados?: "))

dias *= 60
km *=0.15
total = dias + km
print("Total a pagar: R${:.2f}".format(total))
