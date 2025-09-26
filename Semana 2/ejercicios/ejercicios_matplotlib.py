
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns




#ejercicio 1

#crea un grafico de lineas

# years = [2010,2011,2012,2013]
# sales = [100,120,140,160]
# plt.plot(years,sales,label="Sales Trend",color="blue",marker="o")
# plt.title("Sales over Years")
# plt.xlabel("Years")
# plt.ylabel("Sales")
# plt.legend()
# plt.show()

# #grafico de barras

# categories = ["Electronics", "Clothing", "Groceries"]
# revenue = [250, 400, 150]

# plt.bar(categories,revenue,color="green")
# plt.title("Revenue by Category")
# plt.show()

# #diagrama de dispersion

# hours_studied = [1,2,3,4,5]
# exam_scores = [50,55,65,70,85]
# plt.scatter(hours_studied,exam_scores,color="red")
# plt.title("Horas de estudio vs Puntuacion de examenes")
# plt.xlabel("Horas estudiadas")
# plt.ylabel("Puntuacion examenes")
# plt.show()


#ejercicio 2

#https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv

# #cargamos los datos
# df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")
# print(df)
# del df["species"]
# #calcular la matriz de correlacion
# correlation_matrix = df.corr()

# #mapa de calor
# sns.heatmap(correlation_matrix,annot=True,cmap="coolwarm")
# plt.title("Mapa de calor")
# plt.show()

#ejercicio 3 crea un histograma con multiples dataset superpuestos

# Notas de estudiantes en tres asignaturas
# math_scores     = [65, 70, 72, 75, 80, 85, 88, 90, 92, 95, 100, 67, 73, 78, 82]
# science_scores  = [55, 60, 65, 70, 75, 78, 80, 82, 85, 87, 90, 92, 94, 96, 98]
# history_scores  = [50, 55, 58, 60, 65, 68, 70, 72, 75, 78, 80, 83, 85, 87, 90]

# plt.hist([math_scores,science_scores,history_scores], bins=10, color=["green","red","blue"], edgecolor="black",label=["Math","Science","History"],alpha=0.6)
# plt.title("Histograma de Notas")
# plt.legend()
# plt.show()

#ejercicio 4 usa seaborn para hacer un grafico de violin o un diagrama de caja para visualizar distribuciones

# data = {
#     "Subject": ["Math", "Math", "Math", "Math", "Math",
#                 "Science", "Science", "Science", "Science", "Science",
#                 "History", "History", "History", "History", "History"],
#     "Score": [65, 70, 72, 85, 90,
#               55, 60, 75, 80, 95,
#               50, 58, 68, 72, 85]
# }

# df = pd.DataFrame(data)
# print(df)

# sns.boxplot(x="Subject", y="Score", data=df)
# sns.violinplot(x="Subject", y="Score", data=df)
# plt.show()


#ejercicio 5 combina multiples graficos en una sola figura utilizando subplot de matplotlib

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [150, 200, 250, 300, 280, 350],
    "Expenses": [100, 120, 180, 200, 190, 210]
}

df = pd.DataFrame(data)
print(df)
plt.figure(figsize=(10,8))  # tamaño de toda la figura

plt.subplot(2,2,1)  
plt.plot(df["Month"], df["Sales"], marker="o", color="blue")
plt.title("Sales Over Time")

# 2️⃣ Gráfico de barras
plt.subplot(2,2,2)
plt.bar(df["Month"], df["Sales"], alpha=0.7, label="Sales")
plt.bar(df["Month"], df["Expenses"], alpha=0.7, label="Expenses")
plt.title("Sales vs Expenses")
plt.legend()

# 3️⃣ Histograma
plt.subplot(2,2,3)
plt.hist(df["Sales"], bins=5, color="green", edgecolor="black")
plt.title("Histogram of Sales")

# 4️⃣ Scatter plot
plt.subplot(2,2,4)
plt.scatter(df["Sales"], df["Expenses"], color="red")
plt.title("Sales vs Expenses (Scatter)")
plt.xlabel("Sales")
plt.ylabel("Expenses")

plt.tight_layout()  # ajusta los gráficos para que no se solapen
plt.show()

