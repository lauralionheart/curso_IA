from statistics import mode
#tendencia central -> se compone de la media , la mediana y la moda


#MEDIA
data= [10,20,30,40,50]
mean = sum(data)/len(data)
print("Media: \n", mean)
#mean = np.mean(data) FORMA RAPIDA (numpy)

#MEDIANA La mediana es el valor que se encuentra justo en el centro de un conjunto de datos ordenados.
#Si tienes un número impar de datos, es el valor central.
#Si tienes un número par de datos, es el promedio de los dos valores centrales.

sorted_data = sorted(data)
median = sorted_data[len(data) // 2] if len(data)% 2 != 0 else \
    (sorted_data[len(data) // 2 - 1] + sorted_data[len(data) // 2]) / 2

print("Mediana: ", median)

#MODA
print("Moda: ", mode(data))

#DISPERSION

#varianza:
variance = sum((x - mean) ** 2 for x in data) / len(data)
#variance = np.var(data) FORMA RAPIDA
#desviacion estandar:
std_dev = variance ** 0.5
#std_dev = np.std(data) FORMA RAPIDA 
print("Desviacion estandar: ", std_dev)