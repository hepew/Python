valores=[]
for c in range(0,5):
    v = int(input("Digite um valor: "))
    if c == 0 or v > valores[-1]: #Valores[-1] Significa pegar o último elemento (sempre ele é -1)
        valores.append(v)
        print("Adicionado no final da lista...")
    else:
        pos = 0 #Posição
        while pos < len(valores): #Ele vai repetir os 5 números, que está em looping no for
            if v <= valores[pos]: #Se v for menor que valores[na posição pos = 0 (ao looping adiciona +1)]
                valores.insert(pos, v) #Ele vai inserir o v (valor) na posição pos (0)
                print(f"Adicionado na posição {pos} da lista...")
                break
            pos += 1 #Adiciona sempre +1 a cada looping
print("-="*20)
print(f"Os valores digitados em ordem foram {valores}")
