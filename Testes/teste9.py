a = input("Digite algo: ")

verificador = bool
if(verificador == True):
    print("sim")
else: print("não")

print("Tipo primitivo:",type(a))
print("Só tem espaços?", a.isspace())
print("É um número?", a.isnumeric())
print("Só tem letra?", a.isalpha())
print("Está em maiúsculas?", a.isupper())
print("Está em minúsculas?", a.islower())
print("Está capitalizada?", a.istitle()) #Maiúsculas e minúsculas

