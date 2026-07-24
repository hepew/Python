print("Área da parede")
largura = float(input("Largura(M): "))
altura = float(input("Altura(M): "))

area = largura * altura 
tinta = area/2
print("A área é de {:.2f}".format(area))
print("Precisará de {:.2f}L de tinta".format(tinta))