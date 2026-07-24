print("***** Empréstimo *****")
valorCasa = float(input("- Digite o valor da casa: R$"))
salarioComprador = float(input("- Digite o seu salário: R$"))
anospagto = int(input("- Em quantos anos pagará?: "))

prsM = valorCasa / (12 * anospagto)
minimo = salarioComprador * (30/100)

if prsM > minimo:
    print("Para pegar uma casa de \033[32mR${:.2f}\033[m, em {} anos a prestação será de:\033[32m R${:.2f} \033[m".format(valorCasa,anospagto, prsM))
    print("\033[31mEmpréstimo negado. \033[m")
elif prsM <= minimo:
    print("Para pegar uma casa de \033[32mR${:.2f}\033[m, em {} anos a prestação será de:\033[32m R${:.2f}".format(valorCasa,anospagto,prsM))
    print("\033[32mEmpréstimo feito com sucesso! \033[m")
else:
    print("Erro, tente novamente mais tarde.")