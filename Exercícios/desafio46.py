from time import sleep

for c in range(10, -1, -1): #de a 0 (sempre 1 a menos), regredindo -1
    print("\033[35m{}".format(c))
    sleep(1)
print("FELIZ ANO NOVO!")