somaidade =0
idadeT = 0
maioridadeH = 0
nomeVelho = ''
contador = 0
for c in range (0, 4):
    print("----- {}º PESSOA -----".format(c+1))
    nome = str(input("Nome: "))
    idade = int(input("Idade: "))
    sexo = str(input("Sexo [M/F]: "))

    somaidade += idade

    if c == 1 and sexo in 'Mm': #Se for M ou m
        maioridadeH = idade
        nomeVelho = nome
    if sexo in 'Mm' and idade > maioridadeH:
        maioridadeH = idade
        nomeVelho = nome

    if sexo in 'Ff' and idade < 20:
        contador += 1

idadeT = somaidade /4
print("\nA média de idade do grupo é de {} anos".format(idadeT))
print("O homem mais velho se chama {} e tem {} anos".format(nomeVelho,maioridadeH))

if contador >= 1:
    print("Ao todo, tem {} mulheres abaixo de 20 anos.".format(contador))
else:
    print("Nenhuma mulher tem menos de 20 anos.")