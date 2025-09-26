import pandas as pd

#EJERCICIO 1:

data = {
    "Class":["A", "B", "A", "B", "C", "C"],
    "Score":[85,90,88,72,95,80],
    "Age":[15,16,15,17,16,15]
}
#creamos un marco de datos a partir de un diccionario clave-valor
df = pd.DataFrame(data)
#print("Original Dataset: \n", df)

#agrupamos por columna categorica Class y calculamos la media
grouped = df.groupby("Class").mean()
# print(grouped)

#calculamos estadisticas resumidas (media,maximo y minimo) para las columnas numericas (hay que hacer agregacion)

stats = df.groupby("Class").agg(
    {"Score":["mean","max","min"],
     "Age":["mean","max","min"]
     }
)
#print(stats)


#EJERCICIO 2

data = {
    "OrderID": [1, 2, 3, 4, 5, 6, 7, 8],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West"],
    "Category": ["Electronics", "Furniture", "Clothing", "Electronics", 
                 "Furniture", "Electronics", "Furniture", "Clothing"],
    "Product": ["Laptop", "Chair", "T-Shirt", "Smartphone", 
                "Table", "Headphones", "Sofa", "Jacket"],
    "Quantity": [2, 4, 10, 3, 1, 5, 2, 3],
    "Price": [800, 120, 20, 600, 300, 50, 700, 100],
    "Sales": [1600, 480, 200, 1800, 300, 250, 1400, 300],
    "Year": [2022, 2022, 2023, 2023, 2022, 2023, 2022, 2023]
}

df = pd.DataFrame(data)
print("Dataset original: \n", df)

#Agruparlos por region y sumar ventas:

sales_by_region = df.groupby("Region")["Sales"].sum()
print(sales_by_region)

#Agrupar por categorias y calcular promedio de ventas

avg_sales_category = df.groupby("Category")["Sales"].mean()
print(avg_sales_category)


#Usa la tabla pivote para calcular el total de ventas por region y por año

pivot_table = df.pivot_table(
    values="Sales",
    index="Region",
    aggfunc="sum"
)

print("Esta es la tabla pivote: \n", pivot_table)

pivot_table_year = df.pivot_table(
    values="Sales",
    index="Year",
    aggfunc="sum"
)

print("Esta es la tabla pivote por año: \n", pivot_table_year)