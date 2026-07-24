#TOP 20 PRIMEIROS COLOCADOS DA TABELA DO BRASILEIRÃO
from random import betavariate

brasileirao = "Palmeiras", "Flamengo", "Fluminense", "Athletico-PR", "Bragantino", "Bahia", "Coritiba", "São Paulo", "Athlético-MG", "Corinthians", "Cruzeiro", "Botafogo", "Vitória", "Internacional", "Santos", "Grêmio", "Vasco", "Remo", "Mirassol", "Chapecoense"

print("-="*20)
print(f"Lista de times do Brasileirão: {brasileirao}")
print("-="*20)
print(f"Os 5 primeiros são: {brasileirao[0:5]}")
print("-="*20)
print(f"Os 4 últimos são: {brasileirao[-4:]}") #Ou [16:]
print("-="*20)
print(f"Times em ordem alfabética: {sorted(brasileirao)}")
print("-="*20)
print(f"O Chapecoense está na {brasileirao.index("Chapecoense")+1}º posição")
print()
