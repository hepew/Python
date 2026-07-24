nome = str(input("Digite o seu nome: ")).strip()

print("{} em maiúsculas {}".format(nome, nome.upper()))
print("{} em minúsculas {}".format(nome, nome.lower()))
print("Seu nome tem {} letras".format(len(nome) - nome.count(' ')))

separa = nome.split()
print("Seu primeiro nome é {} e ele tem {} letras".format(separa[0], nome.find(' ')))