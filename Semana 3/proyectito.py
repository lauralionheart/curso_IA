import numpy as np 

np.random.seed(42) # Fija la "semilla" aleatoria para asegurar que los resultados sean reproducibles.
X = 2 * np.random.rand(100, 1) # Crea 100 puntos de datos de entrada (X) distribuidos entre 0 y 2.
print(X)
# Genera los valores de salida (y) a partir de la fórmula y = 4 + 3*X,
# y añade 'ruido' aleatorio (np.random.randn) para simular datos del mundo real.
y = 4 + 3 * X + np.random.randn(100, 1) 

# añadir sesgo
# np.c_[] concatena columnas. Agrega una columna de '1s' a la matriz X.
# Esto permite que el modelo aprenda el término independiente (el '4' en y = 4 + 3x).
X_b = np.c_[np.ones((100, 1)), X]

# inicializar parametros
# Inicializa los parámetros (theta) que el modelo debe aprender (theta0 y theta1)
# con dos números aleatorios. El algoritmo intentará que sean 4 y 3.
theta = np.random.randn(2, 1) 
learning_rate = 0.1 # Define el tamaño del paso en cada iteración del descenso de gradiente.
iterations = 1000 # Define cuántas veces se ajustarán los parámetros.


#tarea 1: aplicar la formula matematica para la regresion lineal

def predic(X, theta):
    return np.dot(X, theta)


#tarea 2: utilizar el descenso de gradiente para optimizar los parametros del modelo

def gradient_descent(X, y, theta, learning_rate, iterations):
    m = len(y) # m es el número total de datos (100).
    for _ in range(iterations): # Repite el proceso de ajuste 1000 veces.
        # Calcula el gradiente (la pendiente del error)
        # np.dot(X,theta) - y: Calcula el vector de ERRORES (predicción - real).
        # np.dot(X.T, errores): Multiplica la transpuesta de X por los errores.
        # (1/m) * ...: Calcula el promedio de la pendiente del error.
        gradients = (1/m) * np.dot(X.T, np.dot(X,theta) - y)
        
        # Actualiza los parámetros Theta
        # theta -= ...: Resta un porcentaje (learning_rate) de la pendiente (gradients).
        # Este paso ajusta theta moviéndolo en la dirección opuesta a la pendiente del error.
        theta -= learning_rate * gradients
        
    return theta # Devuelve los parámetros theta optimizados.



#tarea 3: calcular las metricas de evaluacion

def mean_squared_error(y_true, y_pred):
    # (y_true - y_pred)**2: Calcula el error al cuadrado para cada punto.
    # np.mean(...): Calcula el promedio de todos esos errores al cuadrado.
    return np.mean((y_true - y_pred)**2)

def r_squared(y_true, y_pred):
    # ss_res: Suma de los Cuadrados de los RESiduos (Error total del modelo).
    ss_res = np.sum((y_true - y_pred)** 2)
    
    # ss_tot: Suma de los Cuadrados TOTALES (Error que tendrías si solo usaras la media de 'y').
    ss_tot = np.sum((y_true - np.mean(y_true))**2)
    
    # La fórmula es: 1 - (Error del Modelo / Error de la Media)
    return 1 - (ss_res / ss_tot)


#gradiente de descenso
theta_optimized = gradient_descent(X_b, y, theta, learning_rate, iterations)



#predicciones y evaluaciones

y_pred = predic(X_b, theta_optimized)
mse = mean_squared_error(y, y_pred)
r2 = r_squared(y, y_pred)

print("Parametros optimizados (theta): ", theta_optimized)
print("MSE: ", mse)
print("R2: ", r2)