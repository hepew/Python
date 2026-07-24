'''import math
oposto = float(input("Digite valor cateto oposto: "))
adjacente = float(input("Digite valor cateto adjacente: "))
hipotenusa = (oposto**2) + (adjacente**2)
raiz = math.sqrt(hipotenusa)
print("Hipotenusa = {:.2f}".format(raiz))'''

from math import hypot
op = float(input("Digite valor cateto oposto: "))
ad = float(input("Digite valor cateco adjacente:"))
hi = hypot(op, ad)
print("A hipotenusa é {:.2f}".format(hi))