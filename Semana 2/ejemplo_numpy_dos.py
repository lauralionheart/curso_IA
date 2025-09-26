import numpy as np

#Array and scalar broadcasting
arr = np.array([1,2,3])
print(arr + 10)

matrix = np.array([[1,2,3],[4,5,6]])
vector = np.array([1,0,1])  #el vector se suma a cada linea de la matriz

print(matrix + vector)


#funciones de agregacion (calculan estadisticas resumidas para arrays)

arr = np.array([[1,2,3],[4,5,6]])

print("Sum: ", np.sum(arr))
print("Mean: ", np.mean(arr))
print("Max: ", np.max(arr))
print("Min: ", np.min(arr))
print("Standard Deviation: ", np.std(arr)) # La desviación estándar es una medida que nos dice qué tan dispersos están los datos respecto a la media.
print("Sum along rows: ", np.sum(arr, axis = 1)) #suma por fila
print("Sum along columns: ", np.sum(arr, axis = 0)) #suma por columnas

#indexado booleano y filtering

arr = np.array([1,2,3,4,5,6])

evens = arr[arr % 2 == 0]  # filtrado
print("Evens: ", evens)

arr[arr > 3] = 0   # para cambiar valores, util en la creacion de modelos
print("Modified array: ",arr)




#generacion de numeros aleatorios

np.random.seed(42) #sirve para fijar la semilla del generador de números aleatorios de NumPy, Esto garantiza que los resultados sean reproducibles: si corres tu script hoy y mañana, obtendrás los mismos números.

random_array = np.random.rand(3,3)
print("Random array: \n", random_array)

random_integers = np.random.randint(0, 10, size=(2,3))
print("Random Integers: \n", random_integers)

