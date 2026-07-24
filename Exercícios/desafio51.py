#FOR
print("="*30)
print("    10 TERMOS DE UMA P.A.") #Progressão aritimética
print("="*30)

termo = int(input("Primeiro termo: "))
razao = int(input("Razão: "))
decimo = termo + (10 - 1) * razao #Formula da P.A.

for c in range(termo, decimo + razao, razao): #Decimo + razao (pra adicionar o 10º número)
    print(c, end=' -> ')
print("ACABOU")
