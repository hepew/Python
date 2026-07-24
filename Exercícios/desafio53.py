print("PALÍNDROMOS")

frase = str(input("Digite uma frase: ")).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = junto[::-1] #Jeito mais fácil

'''
inverso = ''

for letra in range(len(junto) - 1, -1, -1): 
            #Da ultima letra até a primeira, voltando uma letra
    inverso += junto[letra]
'''

print("O inverso de {} é {}".format(junto, inverso))

if inverso == junto:
    print("Tempos um palíndromo!")
else: print("A frase não é um palíndromo.")




