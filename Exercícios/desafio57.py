print("SEXO DE UMA PESSOA")

sexo = str(input("Digite seu sexo[M/F]: ")).strip().upper()

while sexo not in 'MF':
    sexo = str(input("ERRO, digite novamente. Digite seu sexo[M/F]: ")).strip().upper()[0]
print("Seu sexo é {}".format(sexo))