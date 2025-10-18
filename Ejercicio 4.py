print("-------Calculador de determinantes de matrices------")
print("by: El aplicado, pa que no jodan")

f1v1 = int(input("Ingrese el primer valor de la primera funcion: "))
f1v2 = int(input("Ingrese el segundo valor de la primera funcion: "))
f2v1 = int(input("Ingrese el primer valor de la segunda funcion: "))
f2v2 = int(input("Ingrese el segundo valor de la segunda funcion: "))

fun1 = [f1v1, f1v2]
fun2 = [f2v1, f2v2]

#Resolución sencilla putos
diag1 = f1v1*f2v2
diag2 = f1v2*f2v1

deter = diag1-diag2

print("La determinante de: \n",f1v1,"x ",f1v2,"y\n",f2v1,"x",f2v2,"y")
print("Es =",deter)
