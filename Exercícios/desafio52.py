n = int(input("Digite um número: "))
contador = 0
for c in range(1, n + 1):
    if n % c == 0:
        print('\033[33m', end='')
        contador +=1
    else:
        print("\033[31m", end='')
    print("{}\033[m".format(c), end=' ')


print("\nO número {} foi divisível {} vezes".format(n, contador))
if contador == 2:
    print("{} é um número PRIMO.".format(n))
else:
    print("{} não é um número PRIMO.".format(n))
