
# #LIMPIEZA DE DATOS CON PANDA

# df = df.dropna() #elimina filas con valores faltantes
# df = df.dropna(axis = 1) # elimina columna con valores faltantes
# df["column_name"] = df["column_name"].fillna(0) #para ingresar valores (0) 

# df.fillna(method="ffill") #relleno hacia delante
# df.fillna(method="bfill") #relleno hacia atras

# df["column_name"] = df["column_name"].interpolate() #agregara valores faltantes basados en los datos que estan disponibles


# #TRANSFORMACION DE DATOS

# df = df.rename(columns={"old_name": "new_name"}) # para renombrar nombre de  columnas
# df["column_name"] = df["column_name"].astype("float") # para cambiar el tipo de dato de la columna
# df["column_name"] = pd.to_datetime(df["column_name"]) # para convertir a fecha y hora

# df["new_column"] = df["existing_column"] * 2  #crear una nueva columna y añadimos valor respecto a una existente
# combined = pd.concat([df1,df2, axis=0]) # combinara los 2 primeros marcos de datos a lo largo de las filas 
# combined = pd.concat([df1,df2, axis=1]) # para columnas

# merged = pd.merge(df1,df2,on="common_column")
# merged = pd.merge(df1,df2, how="left",on="common_column") #inner left
# merged = pd.merge(df1,df2, how="inner",on="common_column") #union interna

# joined = df1.join(df2, how="inner") #alineacion de indices sin saber el nombre de la columna







