from random import randint
pontuacao = total = 0

print("~"*30)
print("VAMOS JOGAR PAR OU ÍMPAR")
print("~"*30)

while True:
    m = randint(0,10) #Valor da máquina
    n = int(input("Diga um valor: "))
    while n < 0 or n > 10:
        n = int(input("Diga um valor (Escolha entre 0-10): "))

    total = m + n
    tipo = " "
    while tipo not in "PI":
        tipo = str(input("Par ou Ímpar? [P/I]: ")).strip().upper()[0]

    print("-"*50)
    print(f"Você jogou {n} e o computador jogou {m}. Total de {n + m} DEU ",end='')
    print("PAR" if total % 2 == 0 else "ÍMPAR")

    if tipo == 'P':
        if total % 2 == 0:
            print("\033[32mVocê VENCEU!\033[m")
            pontuacao += 1
        else :
            print("\033[31mVocê PERDEU!\033[m")
            break
    if tipo == 'I':
        if total % 2 == 1:
            print("\033[32mVocê VENCEU!\033[m")
            pontuacao += 1
        else:
            print("\033[31mVocê PERDEU!\033[m")
            break
print("=*"*20)
if pontuacao == 0: print(f"GAME OVER! Você venceu nenhuma vez.")
elif pontuacao == 1: print(f"GAME OVER! Você venceu 1 vez.")
else: print(f"GAME OVER! Você venceu {pontuacao} vezes.")
print("=*"*20)
