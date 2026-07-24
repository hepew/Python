"""def somar(a=0, b=0, c=0):
	s = a+b+c
	return s
r1 = somar(1,2,3)
r2 = somar(4,5,6)
print(f'Meus calculos deram {r1}, {r2}')"""

def teste():
    global a
    a = 5
    b = 4
    print(f'A global vale {a}')  # 5
    print(f'B local vale {b}')  # 4

teste()
b = 10
print(f'B global vale {b}')
print(f'A global vale {a}')
