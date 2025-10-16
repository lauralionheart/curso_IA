# =============================================================================
# INTRODUCCIÓN A LAS COMPRENSIONES DE LISTA (LIST COMPREHENSIONS)
# =============================================================================

# Sintaxis general: [expresion for item in iterable if condition]

# --- Ejemplos Básicos (Transformación) ---
print("--- Ejemplos Básicos de Transformación ---")

# 1. Cuadrados de los primeros 10 números (rango)
# Crea una lista elevando al cuadrado (x**2) cada número (x) del 0 al 9.
squares = [x**2 for x in range(10)] 
print(f"Cuadrados del 0 al 9: {squares}")

# 2. Cuadrados de una lista predefinida
numeros = [1, 2, 3, 4, 5]
# Aplica la misma operación de elevación al cuadrado a cada elemento de la lista 'numeros'.
lista = [x**2 for x in numeros]
print(f"Cuadrados de [1,2,3,4,5]: {lista}")

# ---
print("\n--- Comprensiones con CONDICIONALES (Filtrado) ---")
# La cláusula 'if' se coloca AL FINAL para filtrar elementos.

# 3. Filtrar números pares
numeros = [1, 2, 3, 4, 5, 6, 7]
# Incluye 'x' en la nueva lista SOLO si 'x' es divisible por 2 (es par).
evens = [x for x in numeros if x % 2 == 0]
print(f"Números pares: {evens}")

# 4. Filtrar por longitud de cadena
lista_nombres = ["Alicia", "Yoseline", "Zoe", "Paca"]
# Incluye 'nombre' en la nueva lista SOLO si su longitud es menor que 4.
nombres = [nombre for nombre in lista_nombres if len(nombre) < 4]
print(f"Nombres con menos de 4 letras: {nombres}")

# ---
print("\n--- Comprensiones con CONDICIONALES (Asignación o Expresión Ternaria) ---")
# La cláusula 'if/else' se coloca AL PRINCIPIO, antes del 'for', para decidir qué valor asignar.

# 5. Etiquetar Par/Impar
numeros = [1, 2, 3, 4, 5, 6]
# Para cada 'x': si es par, el valor es "Par"; si no, es "Impar".
labels = ["Par" if x % 2 == 0 else "Impar" for x in numeros]
print(f"Etiquetas Par/Impar: {labels}")


# =============================================================================
# GESTOR DE CALIFICACIONES DE ESTUDIANTES (Aplicación Práctica)
# =============================================================================

print("\n\n################ GESTOR DE CALIFICACIONES ################")

# 1. Obtener y convertir la entrada del usuario
input_usuario = input("Introduce las puntuaciones de los estudiantes separadas por comas (ej: 95, 82, 45, 78): ")

# La primera list comprehension:
# a) Divide la cadena por ", " (split).
# b) Convierte cada elemento a entero (int()).
# c) Almacena los resultados en 'puntuaciones'.
puntuaciones = [int(puntuacion) for puntuacion in input_usuario.split(", ")]
print(f"Puntuaciones ingresadas: {puntuaciones}")


# 2. Asignar los grados (Uso avanzado de if/else anidados)
# Esta es una expresión ternaria anidada (múltiples if/else) para asignar una letra.
grados = [
    # Si la puntuación es >= 90, el grado es "A".
    "A" if score >= 90 else
    # Si la puntuación es >= 80, el grado es "B".
    "B" if score >= 80 else
    # Si la puntuación es >= 70, el grado es "C".
    "C" if score >= 70 else
    # Si la puntuación es >= 50, el grado es "D" (Aprobado mínimo).
    "D" if score >= 50 else
    # En cualquier otro caso (menos de 50), es "F".
    "F" 
    for score in puntuaciones
]

# 3. Filtrar estudiantes por estado (Aprobado/Suspenso)
# Filtra las puntuaciones que son 50 o más (>= 50).
estudiantes_aprobados = [puntuacion for puntuacion in puntuaciones if puntuacion >= 50]
# Filtra las puntuaciones que son menos de 50 (< 50).
estudiantes_suspensos = [puntuacion for puntuacion in puntuaciones if puntuacion < 50]

# 4. Mostrar Resultados (Usando zip para combinar listas)
print("\n--- Grados de los estudiantes ---")
# zip() combina 'puntuaciones' y 'grados' elemento por elemento.
# enumerate() añade un contador (i) que empieza en 1 (start=1).
for i, (puntuacion, grado) in enumerate(zip(puntuaciones, grados), start=1):
    print(f"Estudiante {i}: Puntuación = {puntuacion}, Grado = {grado}")

print("\n--- Resumen ---")
# Imprime el conteo de las listas filtradas previamente.
print(f"Estudiantes Aprobados: {len(estudiantes_aprobados)}")
print(f"Estudiantes Suspensos: {len(estudiantes_suspensos)}")