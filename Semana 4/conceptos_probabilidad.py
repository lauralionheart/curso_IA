# ESPACIO MUESTRAL: se representa como el conjunto de todos los resultados posibles en un evento aleatorio. 1-6 en un dado
# EVENTO: subconjunto del espacio muestral. Lanzar un numero par por ejemplo o impar (a la hora de tirar el dado)
# PROBABILIDAD CONDICIONAL: probabilidad de que ocurra un evento A dado que B ha ocurrido
# INDEPENDENCIA: 2 elementos A Y B son independientes si P(AnB) = P(A) . P(B)
# VARIABLE ALEATORIAs: asigna resultados de un experimento aleatorio a valores numericos. HAY DISCRETOS(toma un numero contable de valores, como el numero de caras de una moneda) Y CONTINUOS (altura, peso etc)
# MASA DE PROBABILIDAD (PMF): Describe la distribucion de probabilidad de una variable aleatoria discreta
# FUNCION DE DENSIDAD DE PROBABILIDAD (PDF): distribucion de probabilidad de una vairable aletoria continua

# from itertools import product
import numpy as np

# #Espacio muestral de un lanzamiento de dados

# sample_space = list(range(1,7))

# #Probabilidad de sacar un numero par

# even_numbers = [2,4,6]
# print(len(even_numbers), len(sample_space))
# P_even = len(even_numbers) / len(sample_space)
# print("P(even): ", P_even) #50%
###########################################################

#Variable random: lanzamiento de dados

resultados = np.array([1,2,3,4,5,6])
probabilidades = np.array([1/6] * 6) # hace que el arreglo tenga 6 veces 1/6
print(probabilidades)

#expectativa:

expectation = np.sum(resultados * probabilidades)
print("Expectativa:", expectation)

#varianza y desviacion estandar

variance = np.sum((resultados - expectation)**2 * probabilidades)
std_dev = np.sqrt(variance)
print("Variance: ",variance)
print("Desviacion estandar: ", std_dev)