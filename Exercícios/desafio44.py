preco = float(input("Digite o preço do produto: R$"))

print("Escolha as opções de pagamento: ")
print("1- À vista dinheiro ou cheque")
print("2- À vista no cartão")
print("3- 2x no cartão")
print("4- 3x ou mais no cartão")
escolha = int(input("R: "))

print("Preço original: R${:.2f}".format(preco))
if escolha == 1:
    preco -= (10/100)*preco
    print("Total R${:.2f}".format(preco))
elif escolha == 2:
    preco -= (5/100)*preco
    print("Total R${:.2f}".format(preco))
elif escolha == 3:
    cartao2x = preco / 2
    print("2x de R${:.2f}".format(cartao2x))
    print("Total R${:.2f}".format(preco))
elif escolha == 4:
    preco += (preco * 20/100)
    totalparc = int(input("Quantas parcelas? "))
    parcelas = preco/totalparc
    print("Sua compra será parcelada em {}x de R${:.2f} COM JUROS".format(totalparc,parcelas))
else:
    print("\033[31mErro, tente novamente.\033[m")
print("Total R${:.2f}".format(preco))


