import numpy as np

matrix = np.array([[1,2,3],[4,5,6],[7,8,9]])
vector = np.array([1,0,-1])

result_add = matrix + vector

print("SUMA: \n", result_add)

result_mul = matrix * 2

print("MULTIPLICACION: \n", result_mul)



#GENERAR UN CONJUNTO DE DATOS ALEATORIO

dataset = np.random.randint(1,51,(5,5))  # genera una matriz de valores aleatorios entre 1 y 50 de 5x5

print("Original: \n", dataset)

#los valores que sean mayores a 25 seran 0

dataset[dataset > 25] = 0
print("Datos modificados: \n", dataset)

#calcular la suma total

print("SUMA: \n", np.sum(dataset))
print("MEDIA: \n", np.mean(dataset))
print("STANDARD DEVIATION: \n", np.std(dataset))
