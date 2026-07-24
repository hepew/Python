n = int(input("Digite um número: "))
for c in range (0, 11):
    print("{} x {:2} = {}".format(n, c, c * n))
    #n = numero solicitado
    #c = contador de 0 a 10
    #n * c = numero * for
    #{:2} => Espaça o número em 1 casa (Apenas formatação)