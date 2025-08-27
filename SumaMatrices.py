import numpy as np

filas = int(input("Ingrese la cantidad de filas de la matriz"))
columnas = int(input("Ingrese la cantidad de columnas de la matriz"))

print("\nIngrsese los elementos de la matriz A: ")
elementosA=[]

#MATRIZ A
for i in range(filas):
    filaA=[]
    for j in range(columnas):
        valor=float(input(f"Elemento [{i+1},{j+1}]: "))
        filaA.append(valor)
    elementosA.append(filaA)

A = np.array(elementosA) #Se convierte en una matriz

#MATRIZB

print("\nIngrsese los elementos de la matriz B: ")
elementosB=[]

for i in range(filas):
    filaB=[]
    for j in range(columnas):
        valor=float(input(f"Elemento [{i+1},{j+1}]: "))
        filaB.append(valor)
    elementosB.append(filaB)

B = np.array(elementosB) #Se convierte en una matriz

C = A+B

print("\nMatriz A:")
print(A)
print("\nMatriz B:")
print(B)

print("\nSuma de matrices : ")
print(C)