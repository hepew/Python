import math
angulo = float(input("Digite valor do ângulo: "))

rad = math.radians(angulo)
seno = math.sin(rad)
cosseno = math.cos(rad)
tangente = math.tan(rad)
print("Valor de seno: {:.2f}".format(seno))
print("Valor de cosseno: {:.2f}".format(cosseno))
print("Valor de tangente: {:.2f}".format(tangente))
