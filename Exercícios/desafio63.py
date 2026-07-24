print("Sequencia de fibonacci")

termos = int(input("Quantos termos quer mostrar? "))

t1 = 0
t2 = 1
t3 = 0
cont = 3 #Ja foi 2 casas, agora é a 3º
print("{} -> {}".format(t1, t2), end =" ")

while cont <= termos:
    t3 = t1 + t2
    print("-> {}".format(t3), end=" ")
    t1 = t2
    t2 = t3
    cont += 1
print("-> FIM")
