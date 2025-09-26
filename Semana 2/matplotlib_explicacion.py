#Matplotlib es una libreria de python para hacer graficos estaticos/interactivos/animados

import matplotlib.pyplot as plt

#Basic Plot

# x = [1,2,3,4]
# y = [10,20,25,30]
# plt.plot(x,y)
# plt.show()

# Grafico de lineas (Line Plot)

# plt.plot([1,2,3],[10,20,30], label="Trend", color="orange", linestyle="--", marker="x")
# plt.title("Gráfico de líneas")
# plt.xlabel("Eje X")
# plt.ylabel("Eje Y")
# plt.legend()
# plt.show()

#Gráfico de barras (Bar Chart)

# categories = ["A","B","C"]
# values = [10,15,7]

# plt.bar(categories,values,color="blue")
# plt.title("Gráfico de barras")
# plt.show()

#Histograma

# data = [1,2,2,3,3,3,4,4,4,4]
# plt.hist(data, bins=4, color="green", edgecolor="black")  #bins es el numero de contenedores
# plt.title("Histograma")
# plt.show()

#Diagrama de dispersion (Scatter Plot)

x = [1,2,3,4,5]
y = [10,12,25,30,45]
plt.scatter(x,y,color="red")
plt.title("Diagrama de dispersion")
plt.xlabel("Eje x")
plt.ylabel("Eje y")
plt.legend(["Conjunto de datos 1"])
plt.show()



