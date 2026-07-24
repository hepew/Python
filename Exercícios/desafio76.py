compras = ("Lápis", 1.75, "Borracha", 2.00, "Caderno", 15.90, "Estojo", 25.00, "Trasferidor", 4.20, "Compasso", 9.99, "Mochila", 120.32, "Canetas", 22.30, "Livro", 34.90)

print("-"*30)
print("{:^30}".format("LISTAGEM DE PREÇOS"))
print("-"*30)
for c in range(len(compras)):
    print(compras[c])