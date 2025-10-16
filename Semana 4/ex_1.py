#LANZAMIENTOS DE DADOS Y CALCULAR LAS PROBABILIDADES DE DICHOS EVENTOS
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import uniform
#simulando 10.000 lanzamientos de dados

# lanzamientos = np.random.randint(1,7, size= 10000)
# print(lanzamientos)
# #Calculando probabilidades

# P_even = np.sum(lanzamientos % 2 == 0) / len(lanzamientos) #probabilidad de que salga par
# P_greater_than_4 = np.sum(lanzamientos > 4) / len(lanzamientos) #probabilidad de q salga mayor a 4

# print("P(Even): ", P_even)
# print("P_greater_than_4: ", P_greater_than_4)


#CREAR Y ANALIZAR VARIABLES ALEATORIAS

#tirada de dados
resultados = [1,2,3,4,5,6]
probabilidades = [1 / 6] * 6
plt.bar(resultados,probabilidades, color="blue", alpha=0.7)
plt.title("PMF de una tirada de dados")
plt.xlabel("Resultados")
plt.ylabel("Probabilidad")
plt.show()

#variable continua aleatoria: distribucion uniforme

x= np.linspace(0,1,100) #100 puntos espaciados uniformemente entre 0 y 1
pdf = uniform.pdf(x, loc=0, scale= 1) #llama a la funcion de densidad de probabilidad 
plt.plot(x,pdf,color="red")
plt.title("PDF de uniforme(0,1)")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.show()
