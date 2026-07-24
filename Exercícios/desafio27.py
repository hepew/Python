nome = str(input("Digite seu nome completo: ")).strip()
nomeS = nome.split()

print("Primeiro nome é {}".format(nomeS[0]))
print("Seu último nome é {}".format(nomeS[len(nomeS)-1]))