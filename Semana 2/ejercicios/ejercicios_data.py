import pandas as pd
import numpy as np
#EJERCICIO 1
# data = {
#     "Name": ["Alice","Bob",np.nan,"David"],
#     "Age": [25,np.nan,30,35],
#     "Score":[85,90,np.nan,88],
# }

# df = pd.DataFrame(data)
# print("Original Dataset: \n",df)

# #Vamos a llenar los valores faltantes
# df["Age"] = df["Age"].fillna(df["Age"].mean()) #estamos rellenando los datos faltantes de la columna Age con la media de todas los datos
# df["Score"] = df["Score"].interpolate() # estima un valor en funcion de los valores que ya hay

# print("Dataset: \n",df)

# df = df.rename(columns={"Name":"Student_Name", "Score":"Exam:Score"}) #vamos a renombrar el nombre de estas columnas con rename
# print("Dataset: \n",df)

#EJERCICIO 2 

df1 = pd.DataFrame({
    "ID":[1,2,3],
    "Name":["Alice","Yoselin","Charlie"],
    "Age":[25,30,35],
})

df2 = pd.DataFrame({
    "ID":[1,2,3],
    "Score":[85,90,95]
})

print("Primer Conjunto de datos: \n", df1)
print("Segundo Conjunto de datos: \n", df2)

merged = pd.merge(df1,df2,how="inner",on="ID")
print("Dataset con merge:\n", merged)

merged["Score Percentage"] = (merged["Score"]/200) * 100
print("Merged con nueva columna: \n", merged)

#EJERCICIO, ELIMINAR COLUMNA CON MENOS DE 50% VALIDOS

df = pd.DataFrame({
    "A": [1, np.nan, 3, 4],
    "B": [np.nan, np.nan, np.nan, 7],
    "C": [10, 20, 30, 40]
})

print("Dataset completo:\n", df)

df_clean = df.dropna(axis=1, thresh=len(df)*0.5)
print(len(df))
print("Limpio: \n", df_clean)

