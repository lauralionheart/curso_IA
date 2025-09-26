import numpy as np

arr = np.array([1,2,3,4])

#print(arr)

zeroes = np.zeros((3,3)) # crea una matrix 3x3 de ceros
#print(zeroes)

ones = np.ones((2,4))
#print(ones)
###################################
range_array = np.arange(1,10,2)  # espaciado, va del 1 al 10 pero de 2 en 2
print("ARANGE: \n", range_array)

linspace_array = np.linspace(0,1,5) #devuelve los numeros espaciados que digamos espaciados uniformemente entre el intervalo que pongamos
print("LINSPACE:\n", linspace_array)


arr_dos = np.array([1,2,3,4,5,6])
reshaped = arr_dos.reshape((2,3)) # recrea el array como una matriz 2x3
print("RESHAPED\n", reshaped)

expanded = arr_dos[:, np.newaxis]  #le añade una nueva dimension (nuevo eje para cada elemento, en este caso 6)
print("EXPANDED: \n", expanded)



#OPERACIONES CON MATRICES
print("OPERACIONES BÁSICAS: \n")
a = np.array([1,2,3])
b = np.array([4,5,6])

print(a + b)
print(a * b)
print(a / b)

#con elementos de un array
arr = np.array([4,16,25])
print(np.sqrt(arr)) # raiz cuadrada
print(np.sum(arr)) # suma
print(np.mean(arr)) # media
print(np.max(arr)) # el maximo 


#indexing
arr = np.array([10, 20, 30, 40, 50])
print(arr[2]) 
print(arr[-1]) # te da el ultimo elemento
print(arr[1:4]) # del 1 al 4 sin contar el 4
print(arr[:3]) # todo hasta el indice 3 (sin contar el 3)
print(arr[3:]) # todo desde el indice 3


#transpose (transposicion, intercambio de filas por columnas)

matrix = np.array([[1,2,3],[4,5,6],[7,8,9]])

transpose = matrix.T
print(transpose)



#EJERCICIO 1 CREAR MATRIZ 4X4 Y CALCULAR LA SUMA DE SUS FILAS Y COLUMNAS
print("EJERCICIO 1: \n")
matrix = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]])

# Suma de filas (axis=1 → suma a lo largo de las columnas)
print("Suma de filas:", np.sum(matrix, axis=1))

# Suma de columnas (axis=0 → suma a lo largo de las filas)
print("Suma de columnas:", np.sum(matrix, axis=0))


#EJERCICIO 2: NORMALIZAR UN ARRAY

print("EJERCICIO: Normalizar un array (0 a 1)\n")

# Array de ejemplo
arr = np.array([10, 20, 30, 40, 50])

# Normalización min-max
normalized = (arr - np.min(arr)) / (np.max(arr) - np.min(arr))

print("Array original:", arr)
print("Array normalizado:", normalized)


