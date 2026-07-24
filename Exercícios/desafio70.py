print("-"*45)
print("{:^45}".format("LOJA DO BAIRRO"))
print("-"*45)

menorP = ""
soma = pMaiscaro = menor = contador = 0

while True:
    contador += 1
    produto = str(input("Nome do produto: "))
    nomeProduto = produto

    preco = float(input("Preço: R$ "))
    soma += preco

    if contador == 1 or preco < menor:
        menor = preco
        menorP = nomeProduto

    if preco > 1000:
        pMaiscaro += 1

    continuar = " "
    while continuar not in "SN":
        continuar = str(input("Quer continuar[S/N]: ")).strip().upper()[0]
    if continuar == "N":
        break

print("{:-^40}".format(" FIM DO PROGRAMA "))
print(f"O total da compra foi R${soma:.2f}")
print(f"Temos {pMaiscaro} produtos custando mais de R$1000.00")
print(f"O produto mais barato foi {menorP} que custa R${menor:.2f}")
