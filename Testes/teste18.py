nome = str(input("Qual é o seu nome? "))

if nome == "Henry":
    print("Olá, vejo que sou eu, {}!".format(nome))
elif nome == "PEPE":
    print("EL PEPE")
elif nome in "Cloe Pepe Joca João": #Conta Cloe, Pepe, Joca, João
    print("Você tem um nome diferente!")
else:
    print("Olá {}, seu nome é normal".format(nome))

print("Tenha um bom dia, {}!".format(nome))