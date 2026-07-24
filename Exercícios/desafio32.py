from datetime import date
ano = int(input("Que ano quer analizar? Digite 0 para ano atual: "))

if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
#A cada 4 anos e diferente dos anos múltiplos de 100 que não são múltiplos de 400
    print("O ano {} é BISSEXTO".format(ano))
else:
    print("O ano {} NÃO é BISSEXTO".format(ano))