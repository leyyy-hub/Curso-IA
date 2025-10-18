import numpy as np 
import pandas as pd 


print("------Bienvenido al multiplicador de matrices-------\n\n")
print("Ingrese las dimensiones de la matriz: ")


filA = int(input("Ingrese la cantidad de filas de la matriz A: "))
colA = int(input("Ingrese la cantidad de columnas de la matriz A: "))
filB = int(input("Ingrese la cantidad de filas de la matriz B: "))
colB = int(input("Ingrese la cantidad de columnas de la matriz B: "))


if colA != filB:
    print("\nError: el número de columnas de A debe ser igual al número de filas de B.")

else:
    numA = filA * colA
    numB = filB * colB


    #Bloque de ingreso de matriz A
    print(f"\nIngrese los {numA} valores de la matriz A:")
    valoresA = []
    for i in range(numA):
        valor = int(input(f"Valor {i+1}: "))
        valoresA.append(valor)
    A = np.array(valoresA).reshape(filA, colA)

    print("\nMatriz A ingresada:")
    print(A)


    #Bloque de ingreso de matriz B
    print(f"\nIngrese los {numB} valores de la matriz B:")
    valoresB = []
    for i in range(numB):
        valor = int(input(f"Valor {i+1}: "))
        valoresB.append(valor)
    B = np.array(valoresB).reshape(filB, colB)

    print("\nMatriz B ingresada:")
    print(B)


    filC = len(A)
    colC = len(B[0])
    C = [[0 for _ in range(colC)] for _ in range(filC)]


    for i in range(filC):         
        for j in range(colC):       
            suma = 0
            for k in range(len(B)): 
                suma += A[i][k] * B[k][j]
            C[i][j] = suma


    C[i][j] = int(suma)
    C = np.array(C)
    print("\nMatriz resultado (A x B):")
    print("C = ")
    print(C)