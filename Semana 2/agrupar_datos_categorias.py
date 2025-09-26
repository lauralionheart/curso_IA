import pandas as pd

#AGRUPAR DATOS

df = pd.DataFrame({
    "category_column": ["A", "A", "B", "B", "C"],
    "numeric_column": [10, 20, 30, 40, 50]
})

grouped = df.groupby("category_column")

for name,group in grouped:
    print(name)
    print(group)


print(grouped.mean())
print(grouped.sum())

print(df.groupby("category_column")["numeric_column"].mean())

#funcion de agregacion donde especificamos la columna y de esa columna lo que estamos buscando
print(df.groupby("category_column").agg({"numeric_column":["mean","max","min"]}))  

#tabla pivote
pivot = df.pivot_table(
    values= "numeric_column",
    index="category_column",
    aggfunc="mean"
)

#agregacion personalizada

def range_func(x):
    return x.max() - x.min()

df.groupby("category_column")["numeric_column"].agg(range_func)

################## las funcionalidades mas comunes
df.groupby("category_column")["numeric_column"].mean()
df.groupby("category_column")["numeric_column"].max()
df.groupby("category_column")["numeric_column"].min()
#############################################





