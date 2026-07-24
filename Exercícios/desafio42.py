n1 = float(input("Segmento #1: "))
n2 = float(input("Segmento #2: "))
n3 = float(input("Segmento #3: "))

if n1 < n2 + n3 and n2 < n1 + n3 and n3 < n1 + n2:
    print("Os segmentos acima \033[32mPODEM\033[m formar triângulo.")
    if n1 == n2 == n3:
        print("\033[35mEquilátero\033[m, todos os lados iguais.")
    elif n1 != n2 != n3 != n1: #(n1 != n2, n2 != n3 e n3 != n1 FORMA CORRETA)
        print("\033[35mEscaleno\033[m, todos os lados diferentes.")
    else:
        print("\033[35mIsósceles\033[m, dois lados iguais.")
else:
    print("Os segmentos acima \033[31mNÃO PODEM\033[m formar triângulo")