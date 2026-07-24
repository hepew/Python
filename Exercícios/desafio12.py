preco = float(input("Digite o preço: R$"))

preco -= (5/100) * preco
print("Com o desconto de 5%, fica R${:.2f}".format(preco))