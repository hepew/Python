c = "S"
soma = cont = maior = menor = media = 0

while c == 'S':
    n = int(input("Digite um número: "))
    soma += n
    cont += 1

    if cont == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    c = str(input("Quer continuar? [S/N]: ")).strip().upper()[0] #Primeiro caractere

media = soma / cont
print("Você digitou {} números e a média foi de {:.2f}".format(cont, media))
print("O maior valor foi {} e o menor foi {}".format(maior, menor))


