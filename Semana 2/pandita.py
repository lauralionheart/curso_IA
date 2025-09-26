import pandas as pd

s = pd.Series([10,20,30], index=["a","b","c"])
print(s)

data = {"Name": ["Alice","Bob"], 
        "Age":[25,30]
        }
df = pd.DataFrame(data) #convertir a dataframe
print(df)

# df = pd.read_csv("data.csv") # para cargar datos de un archivo csv
# df = pd.read_excel("data.xlsx") #para cargar datos de un archivo xlsx

# guardado de datos

# df.to_csv("data.csv", index=False) #el index false para no añadir la columna adicional, la de 0,1,2 ...
# df.to_excel("data.xlsx")


#OPERACIONES BASICAS

#VISUALIZACION DE DATOS

# print(df.head()) #primeras 5 filas de datos
# print(df.tail(3)) #ultimas filas o si le pones numero, pues las n ultimas filas
# print(df.info()) #resumen de informacion de un marco de datos
# print(df.describe()) #resumen estadistico del marco de datos

#SELECCION E INDEXACION

# print(df[["Name","Age"]])  # para seleccionar varias columnas se pone doble corchete
# print(df[df["Age"] > 25]) # filtrara filas donde la edad es mayor a 25
# print(df.iloc[0]) # dara la primera fila por posicion
# print(df.iloc[:,0]) # dara la primera columna por posicion
# print(df.loc[0]) # primera fila por etiqueta de indice
# print(df.loc[:,"Name"]) # por nombre de columna



data_dos = {
    "Nombre": ["Ana", "Luis", "María"],
    "Edad": [23, 30, 27],
    "Salario": [2000, 2500, 2200]
}

df_2 = pd.DataFrame(data_dos)
print(df_2)

#añado nueva columna de un bono del 20 %

df_2["Bono"] = df_2["Salario"] * 0.20
print(df_2)


