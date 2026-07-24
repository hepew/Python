from datetime import date
atual = date.today().year # Ano atual

nasci = int(input("Digite sua data de nascimento(AAAA): "))
idade = atual - nasci #Ano para se alistar

print('''
    ESCOLHA SEU SEXO
DIGITE (M) PARA MASCULINO
DIGITE (F) PARA FEMININO''')
sexo = str(input("R: "))

if sexo == 'f' or sexo =='F':
    print("\033[36mComo você é mulher, não é obrigada se alistar.\033[m")

print("Você nasceu em \033[35m{}, tem {} anos em {}.\033[m".format(nasci, idade, atual))
if idade < 18:
    tempo = 18 - idade  # Tempo de alistar
    print("Você tem {} anos, falta {} anos para poder se alistar.".format(idade, tempo))
    ano = atual + tempo
    print("Seu alistamento será em \033[32m{}\033[m.".format(ano))
    print("\033[31mVocê ainda não pode se alistar.\033[m")
elif idade == 18:
    print("\033[32mVocê tem que se alistar imediatamente!")
else:
    tempo = idade - 18
    print("Você já deveria ter se alistado há \033[31m{} anos.\033[m".format(tempo))
    foi = atual - tempo
    print("Seu alistamento foi em \033[31m{}.".format(foi))