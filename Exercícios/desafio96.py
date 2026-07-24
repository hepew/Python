def area(l, c):
    total = l * c
    print(f'A área de um terreno {l}x{c} é de {total}m²')

print('Controle de Terrenos')
print('-'*30)

largura = float(input('LARGURA(m): '))
comprimento = float(input('COMPRIMENTO(m): '))

area(largura, comprimento)