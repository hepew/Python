distancia = float(input("Qual é a distância da viagem?(KM): "))

'''
JEITO (1)
if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45
print("O custo foi de R${:.2f}".format(preco))
'''

'''
JEITO (2)
'''
preco = distancia * 0.5 if distancia <=200 else distancia * 0.45
#se distancia <= 200 -> calcula distancia * 0.5 -> se não -> calcula distancia * 0.45
print("O custo foi de R${:.2f}".format(preco))

