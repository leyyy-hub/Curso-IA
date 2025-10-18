import numpy as np 

f1v1 = int(input("Ingrese el primer valor de la primera funcion: "))
f1v2 = int(input("Ingrese el segundo valor de la primera funcion: "))
f2v1 = int(input("Ingrese el primer valor de la segunda funcion: "))
f2v2 = int(input("Ingrese el segundo valor de la segunda funcion: "))

matriz = np.array([[f1v1,f1v2],[f2v1,f2v2]])

diag1 = matriz[0, 0] * matriz[1, 1]
diag2 = matriz[0, 1] * matriz[1, 0]

det = diag1 - diag2

print("La determinante de: \n",f1v1,"x ",f1v2,"y\n",f2v1,"x",f2v2,"y")
print("Es =",det)