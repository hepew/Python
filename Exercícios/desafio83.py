"""
expressao = str(input("Digite a expressão: "))
if expressao.count("(") == expressao.count(")"):
    print("Sua expressão está válida")
else:
    print("Sua expressão está errada")
"""

expressao = str(input("Digite a expressão: "))
pilha = []
for simb in expressao:
    if simb == "(":
        pilha.append("(")
    elif simb == ")":
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(")")
            break
if len(pilha) == 0:
    print("Sua expressão está válida!")
else:
    print("Sua expressão está errada.")