# Importar la función necesaria de SciPy (requiere 'pip install scipy')
from scipy.stats import ttest_ind
import numpy as np 

# ----------------------------------------------------
# 1. GENERACIÓN DE DATOS
# ----------------------------------------------------

# Datos de muestra del Grupo 1
group1 = np.array([12, 14, 15, 16, 17, 18, 19]) 

# Datos de muestra del Grupo 2
group2 = np.array([11, 13, 14, 15, 16, 17, 18])

# ----------------------------------------------------
# 2. REALIZAR EL TEST T
# ----------------------------------------------------

# Realiza el Test t para muestras independientes:Este test se usa para determinar si existe una diferencia estadísticamente significativa entre las medias de dos grupos de datos no relacionados (independientes).
# Devuelve la T-Statistic y el P-Value
t_stat, p_value = ttest_ind(group1, group2)

print(f"T-Statistic: {t_stat:.4f}") 
print(f"P-Value: {p_value:.4f}") 

# ----------------------------------------------------
# 3. INTERPRETACIÓN DE RESULTADOS
# ----------------------------------------------------

# Nivel de significancia (riesgo de falso positivo)
alpha = 0.05 

# Decisión: Si el P-Value es menor que Alpha, se rechaza la Hipótesis Nula.
if p_value <= alpha:
    # El P-Value es bajo: la diferencia observada es estadísticamente significativa.
    print("Resultado: Rechazar la hipótesis nula: existe una diferencia significativa entre las medias de los grupos.")
else:
    # El P-Value es alto: no hay evidencia suficiente para decir que la diferencia es real.
    print("Resultado: NO se rechaza la hipótesis nula: no hay evidencia de diferencia significativa entre las medias.")