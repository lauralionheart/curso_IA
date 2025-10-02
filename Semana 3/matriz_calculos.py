import numpy as np

A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])

print("Suma: \n", A+B)
print("Resta \n", B-A)

#Multiplicacion escalar 

C = 2 * A
print("Scalar Multiplication \n", C)


#Multiplicacion de matrices (el numero de columnas de la primera matrix tiene q ser igual q el numero de filas de la 2a matriz)

result = np.dot(A,B)
print(result)


#Matrix identidad (LA DIAGONAL SON TODOS 1)
I = np.eye(3)
print("Matriz identidad \n", I)

#Matriz Zero (Todos los elementos son 0)

Z = np.zeros((2,3))
print("Matriz de ceros \n", Z)

#Matriz diagonal (Todos los elementos excepto la diagonal son ceros)

D = np.diag([1,2,3]) #los valores de la diagonal
print("Matriz diagonal \n", D)



