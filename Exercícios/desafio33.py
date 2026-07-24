n1 = int(input("#1: "))
n2 = int(input("#2: "))
n3 = int(input("#3: "))

'''
JEITO (1)
maior = -1
menor = -1
#MAIOR
if n1 > n2 and n1 > n3:
    maior = n1
if n2 > n1 and n2 > n3:
    maior = n2
if n3 > n1 and n3 > n2:
    maior = n3
#MENOR
if n1 < n2 and n1 < n3:
    menor = n1
if n2 < n1 and n2 < n3:
    menor = n2
if n3 < n1 and n3 < n2:
    menor = n3
    
print("O maior valor digitado foi {}".format(maior))
print("O menor valor digitado foi {}".format(menor))
'''
#JEITO (2)
menor = n1
if n2 < n1 and n2 < n3:
    menor = n2
if n3 < n2 and n3 < n2:
    menor = n3
maior = n1
if n2 > n1 and n2 > n1:
    maior = n2
if n3 > n1 and n3 > n2:
    maior = n3
print("O menor valor é {}".format(menor))
print("O maior valor é {}".format(maior))