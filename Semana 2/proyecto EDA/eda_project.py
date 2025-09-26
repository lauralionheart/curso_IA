#EDA (análisis exploratorio de datos) implica resumir conjuntos de datos para descubrir patrones, relaciones y conocimientos
#Pasos de EDA
#1- LIMPIEZA DE DATOS, MANEJAR DATOS FALTANTES, ELIMINAR DUPLICADOS Y CORREGIR INCONSISTENCIAS
#2- TRANSFORMACION DE DATOS, CAMBIAR TIPOS DE DATOS, NORMALIZAR DATOS Y CREAR NUEVAS CARACTERISTICAS SI ES NECESARIO
#3- AGREGACION Y FILTRADO, RESUMIR DATOS Y APLICAR FILTROS PARA CENTRARSE EN ASPECTOS ESPECIFICOS

#identificar patrones, tendencias y correlaciones 
#crear hipotesis

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#TAREA 1: Limpieza de datos, agregacion y filtrado

#cargamos el conjunto de datos a traves del link csv
df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")


#inspeccionamos los datos
# print(df.info())
# print(df.describe())

#manejamos los datos faltantes (en este caso hay muchas edades que faltan)
df["Age"] = df["Age"].fillna(df["Age"].median())  # fillna para rellenar los datos nulos y median() para rellenarlos con la mediana (no es lo mismo que la media)
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0]) # mode() devuelve los valores mas frecuentes y [0] toma solo el primer valor

# quitamos duplicados
df = df.drop_duplicates()

# filtramos pasajeros en primera clase
first_class = df[df["Pclass"] == 1]
# print("Pasajeros de primera clase: \n", first_class)


#tarea 2 generar visualizaciones para ilustrar ideas clave

#mostrar grafico de barras (tasa de supervivencia por clase)

# survival_by_class = df.groupby("Pclass")["Survived"].mean()
# survival_by_class.plot(kind="bar", color="skyblue")
# plt.title("Survival Rate by class")
# plt.ylabel("Survival Rate")
# plt.show()

#creamos un histograma para la distribucion de la edad

sns.histplot(df["Age"],kde=True,bins=20,color="Purple") #bins = las barras que habrá en total, kde=True dibuja una curva de densidad
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

#diagrama de dispersion de edad vs tarifa

# plt.scatter(df["Age"],df["Fare"],alpha=0.5,color="green")
# plt.title("Age vs Fare")
# plt.xlabel("Age")
# plt.ylabel("Fare")
# plt.show()


