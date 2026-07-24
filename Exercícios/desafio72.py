extenso = ("Zero", "Um", "Dois", "Três", "Quatro", "Cinco", "Seis", "Sete", "Oito", "Nove", "Dez",
           "Onze", "Doze", "Treze", "Quatorze", "Quinze", "Dezesseis", "Dezesessete", "Dezoito",
           "Dezenove", "Vinte")

while True: #Looping infinito
    numeros = int(input("Digite um número entre 0 e 20: "))
    while numeros < 0 or numeros > 20:
        numeros = int(input("Tente novamente. Digite um número entre 0 e 20: "))
    if 0 <= numeros <= 20: #O valor está entre 0 e 20
        print(f"Você digitou o número {extenso[numeros]}")

    continuar = "A"
    while continuar not in "SN":
        continuar = str(input("Você deseja continuar?[S/N]: ")).strip().upper()
    if continuar == "N":
        break
print("\033[35mPrograma encerrado.")