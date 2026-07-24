while True:
    contador = 1
    n = int(input("Quer ver a tabuada de qual valor? "))
    if n < 0:
        break
    print("-"*15)
    while contador <= 10:
        print(f"{n} x {contador} = {n * contador}")
        contador += 1
    print("-"*15)
print("PROGRAMA ENCERRADO. VOLTE SEMPRE!")