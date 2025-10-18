lista = [9,4,5,2,3,1,0,8,7,6]

print("Antes : ", lista)
i = 0
while i < len(lista):
    j = 0
    while j < len(lista)-1:
        if lista[j] > lista[j+1]:
            lista[j], lista[j+1] = lista[j+1], lista[j]
        j += 1
    i += 1

print("Despues :", lista)