#WHILE
print("Gerador de PA")
primeiro = int(input("Primeiro termo: "))
razao = int(input("Razão da PA: "))

termo = primeiro
contador = 1

total = 0
mais = 10
while mais != 0:
    total += mais
    while contador <= total:
        print("{} -> ".format(termo), end='')
        termo += razao
        contador +=1
    print("PAUSA")
    mais = int(input("Quantos termos você quer mostrar a mais? "))
print("FIM")
print("Foram {} termos!".format(contador))