"""
COM IMPORT
from math import factorial
n = int(input("Número para calc. fatorial: "))
f = factorial(n)
print("Fatorial de {} é {}".format(n, f))

COM WHILE
n = int(input("Digite numero para fatorial: "))
c = n
f = 1

print("{}! = ".format(n), end='')
while c > 0:
    print("{}".format(c), end='')
    print(" x "if c > 1 else " = ", end ='')
    f *= c
    c -= 1
print("{}".format(f))

COM FOR

n = int(input("Digite um n para fatorial: "))
c = n
f = 1
print("{}! = ".format(n), end="")
for c in range(n, f, -1):
    print("{}".format(c), end ="")
    print(" x"if c > 0 else " = ", end =" ")
    f *= c
    c -= 1
print("{}".format(f))
"""

#WHILE
n = int(input("Digite numero para fatorial: "))
c = n
f = 1

print("{}! = ".format(n), end='')
while c > 0:
    print("{}".format(c), end='')
    print(" x "if c > 1 else " = ", end ='')
    f *= c
    c -= 1
print("{}".format(f))

