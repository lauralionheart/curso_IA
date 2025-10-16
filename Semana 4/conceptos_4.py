# ====================================================================
# EJERCICIO 1: TEST T PARA MUESTRAS INDEPENDIENTES
# ====================================================================

# CONCEPTO: ¿Son las medias de los dos grupos realmente diferentes?
# Usamos scipy.stats para las funciones estadísticas.

import numpy as np
from scipy import stats

# 1. GENERAR DATOS DE EJEMPLO
np.random.seed(42)
# Simulamos un escenario donde el Grupo A tiene un promedio ligeramente más alto.
# loc es la media (centro), scale es la desviación estándar (dispersión).
grupo_A = np.random.normal(loc=82, scale=5, size=30)  # Ejemplo: Puntuaciones con media 82
grupo_B = np.random.normal(loc=78, scale=5, size=30)  # Ejemplo: Puntuaciones con media 78

# 2. REALIZAR EL T-TEST
# ttest_ind: realiza el Test T, devuelve el T-Statistic y el P-Value.
t_stat, p_value = stats.ttest_ind(grupo_A, grupo_B)

# 3. INTERPRETACIÓN DE RESULTADOS
alpha = 0.05 # Nivel de significancia estándar.

print("--- Test T para Muestras Independientes ---")
print(f"Media Grupo A: {grupo_A.mean():.2f}")
print(f"Media Grupo B: {grupo_B.mean():.2f}")
print(f"T-Statistic (magnitud de la diferencia): {t_stat:.3f}")
print(f"P-Value (probabilidad de azar): {p_value:.3f}")

if p_value < alpha:
    # Si P-Value < 0.05, el resultado es muy raro si H₀ fuera cierta.
    print("\nConclusión: P-Value < 0.05. Se RECHAZA la Hipótesis Nula.")
    print("Existe una diferencia estadísticamente significativa entre las medias de los grupos.")
else:
    # Si P-Value > 0.05, la diferencia podría ser resultado del azar.
    print("\nConclusión: P-Value > 0.05. NO se rechaza la Hipótesis Nula.")
    print("No hay suficiente evidencia de una diferencia significativa.")




# ====================================================================
# EJERCICIO 2: TEST DE CHI-CUADRADO (χ²)
# ====================================================================

# CONCEPTO: Este test determina si existe una asociación o dependencia 
# estadísticamente significativa entre dos variables categóricas.
# Hipótesis Nula (H₀): Las variables son independientes (NO hay relación).
# Hipótesis Alternativa (Hₐ): Las variables NO son independientes (SÍ hay relación).

# EJEMPLO: Analizar si la preferencia de partido político depende del género.

import numpy as np
from scipy.stats import chi2_contingency # Función para realizar el Test Chi-Cuadrado.

# 1. GENERAR DATOS (Tabla de Contingencia)
# Los datos deben estar en una matriz o tabla de contingencia.
# Filas: Género (Hombres, Mujeres)
# Columnas: Partido (A, B)
# La tabla muestra las frecuencias observadas.
tabla_contingencia = np.array([
    [40, 20],  # Fila 1: 40 Hombres votan A, 20 Hombres votan B
    [30, 50]   # Fila 2: 30 Mujeres votan A, 50 Mujeres votan B
])

# 2. REALIZAR EL TEST CHI-CUADRADO
# La función devuelve cuatro valores:
# chi2: El valor de Chi-Cuadrado.
# p: El P-Value (el más importante para la decisión).
# dof: Los grados de libertad (necesarios para el cálculo interno).
# expected: La tabla de frecuencias que se esperaría si H₀ fuera cierta.
chi2, p, dof, expected = chi2_contingency(tabla_contingencia)

# 3. INTERPRETACIÓN DE RESULTADOS
alpha = 0.05 # Nivel de significancia estándar (5%).

print("\n--- Test de Chi-Cuadrado ---")
print("Tabla de Frecuencias Observadas:\n", tabla_contingencia)
print(f"Valor Chi-Cuadrado (χ²): {chi2:.3f}")
print(f"P-Value: {p:.3f}")

if p < alpha:
    # Si el P-Value es bajo, el resultado es raro si H₀ fuera cierta.
    print("\nConclusión: P-Value < 0.05. Se RECHAZA la Hipótesis Nula.")
    print("Existe una asociación estadísticamente significativa entre el género y la preferencia de partido.")
else:
    # Si el P-Value es alto, el resultado es común incluso si H₀ es cierta.
    print("\nConclusión: P-Value > 0.05. NO se rechaza la Hipótesis Nula.")
    print("No hay evidencia suficiente para decir que existe una asociación. Las variables son independientes.")



# ====================================================================
# EJERCICIO 3: ANOVA DE UNA VÍA (Análisis de Varianza)
# ====================================================================

# CONCEPTO: ¿Existe alguna diferencia significativa entre las medias de 3 o más grupos?
# Compara la variabilidad ENTRE grupos contra la variabilidad DENTRO de los grupos.

import numpy as np
from scipy.stats import f_oneway # Función para realizar ANOVA de una vía.

# 1. GENERAR DATOS DE EJEMPLO
np.random.seed(42)
# Simulamos tres métodos de estudio con diferentes medias de rendimiento.
metodo_X = np.random.normal(loc=75, scale=8, size=25) # Media 75
metodo_Y = np.random.normal(loc=80, scale=8, size=25) # Media 80
metodo_Z = np.random.normal(loc=74, scale=8, size=25) # Media 74

# 2. REALIZAR ANOVA
# f_oneway: función que acepta múltiples grupos y devuelve el F-Statistic y el P-Value.
f_stat, p_value = f_oneway(metodo_X, metodo_Y, metodo_Z)

# 3. INTERPRETACIÓN DE RESULTADOS
alpha = 0.05 # Nivel de significancia estándar.

print("\n--- ANOVA de una Vía ---")
print(f"Media X: {metodo_X.mean():.2f}, Media Y: {metodo_Y.mean():.2f}, Media Z: {metodo_Z.mean():.2f}")
print(f"F-Statistic (magnitud de la diferencia entre grupos): {f_stat:.3f}")
print(f"P-Value (probabilidad de azar): {p_value:.3f}")

if p_value < alpha:
    # Si P-Value < 0.05, significa que al menos uno de los métodos es significativamente diferente.
    # (¡Pero el ANOVA no dice CUAL, solo que hay ALGO diferente!)
    print("\nConclusión: P-Value < 0.05. Se RECHAZA la Hipótesis Nula.")
    print("Existe una diferencia significativa en la media de al menos uno de los métodos de estudio.")
else:
    # Si P-Value > 0.05.
    print("\nConclusión: P-Value > 0.05. NO se rechaza la Hipótesis Nula.")
    print("Los métodos de estudio tienen medias de rendimiento que son estadísticamente similares.")