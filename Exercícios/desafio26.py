frase = str(input("Digite algo: ")).strip().upper()

print("Aparece A {} vezes".format(frase.count("A")))
print("Letra A aparece na {} posição pela primeira vez".format(frase.find("A")+1))
print("Letra A aparece na {} posição pela última vez".format(frase.rfind("A")+1)) #rfind = da direita para esquerda