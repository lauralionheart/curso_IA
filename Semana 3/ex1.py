import numpy as np

#Creamos una matriz y un vector
M = np.array([[1,2,3],[4,5,6],[7,8,9]])
V = np.array([1, 0, -1])

#Matriz-vector multiplicacion

result = np.dot(M,V)

print("Matriz-vector multiplicacion: \n", result)

#Exploramos matrices especiales

#matriz identidad
I = np.eye(3)
A = np.array([[1,2,3],[4,5,6],[7,8,9]])

print("A X I: \n", np.dot(A,I))

#matriz diagonal Y zero
D = np.diag([1,7,9])
Z = np.zeros((3,3))

#calcular el determinante e inversa de una matriz 2x2 usando numpy
B = np.array([[2,4], [6,2]])
determinant = np.linalg.det(B)
print("Determinante: \n", determinant)

inverse = np.linalg.inv(B)
print("Inversa: \n", inverse)


