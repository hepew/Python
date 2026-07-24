from operator import itemgetter
from random import randint
jogadores = {
    "j1": randint(1, 6),
    "j2": randint(1,6),
    "j3": randint(1,6),
    "j4": randint(1,6)
}
ranking = {}

for k, v in jogadores.items():
    print(f"{k} tirou {v}")

ranking = sorted(jogadores.items(), key=itemgetter(1), reverse="True")

print("-="*20)
for a, b in enumerate(ranking):
    print(f"{a+1}ª lugar {b[0]} com {b[1]}")
