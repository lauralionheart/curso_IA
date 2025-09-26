#https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv

import pandas as pd

#Cargar Dataset (conjunto de datos)
df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")

#Explorar la estructura

# print("Primeras 5 filas: \n", df.head())

# print("Ultimas 5 filas: \n", df.tail())

# print(df.info())

# print(df.describe()) 

selected_columns = df[["species","sepal_length"]] # seleccionamos la columna species y sepal length
print("Mis columnas seleccionadas: \n",selected_columns)

filtered_rows = df[(df["sepal_length"] > 5.0) & (df["species"] == "setosa")]
print("Filas filtradas: \n", filtered_rows)
