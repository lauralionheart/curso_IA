import os # Importamos 'os' por si queremos manejar el archivo más adelante

# =============================================================================
# REGISTRADOR DE NOTAS DIARIO
# =============================================================================

# Paso 1: Definir el archivo
JORNADA_ARCHIVO = "daily_journal.txt"

# -----------------------------------------------------------------------------
# FUNCIÓN: AÑADIR NOTA
# -----------------------------------------------------------------------------

def añadir_nota():
    """Pide una entrada al usuario y la añade al final del archivo."""
    # El modo "a" (append) añade al final o crea el archivo si no existe.
    entrada_usuario = input("Añade tu entrada: ")
    with open(JORNADA_ARCHIVO, "a") as file:
        # Escribe la entrada seguida de un salto de línea (\n).
        file.write(entrada_usuario + "\n")
        print("✅ Entrada añadida correctamente.")


# -----------------------------------------------------------------------------
# FUNCIÓN: VER ENTRADAS
# -----------------------------------------------------------------------------

def ver_notas():
    """Muestra todas las entradas del diario."""
    try:
        # El modo "r" (read) abre el archivo para lectura.
        with open(JORNADA_ARCHIVO, 'r') as file:
            content = file.read()
            if content.strip(): # Usamos strip() para chequear si hay contenido real (no solo espacios o saltos de línea)
                print("\n--- TUS ENTRADAS DEL DIARIO ---")
                print(content)
            else:
                print("📝 El diario está vacío. ¡Añade tu primera entrada!")
    except FileNotFoundError:
        print("🤷‍♂️ No existe el archivo del diario. Añade una entrada para crearlo.")


# -----------------------------------------------------------------------------
# FUNCIÓN: BUSCAR ENTRADA POR PALABRA CLAVE
# -----------------------------------------------------------------------------

def buscar_entradas():
    """Busca y muestra las líneas que contienen una palabra clave."""
    palabra_clave = input("Introduce la palabra que buscas: ").lower()
    try:
        # El modo "r" abre el archivo para lectura.
        with open(JORNADA_ARCHIVO, 'r') as file:
            # .readlines() lee todo el contenido y lo divide en una lista de líneas.
            # CORRECCIÓN: La variable 'content' es la lista de líneas.
            content = file.readlines()
            
            found_entries = [] # Usamos una lista para guardar las coincidencias
            
            # Recorrer cada línea del archivo
            for entry in content:
                # Comprobar si la palabra clave está en la línea (convirtiendo ambos a minúsculas)
                if palabra_clave in entry.lower():
                    # Añadir la línea limpia (sin saltos de línea al final) a la lista de encontrados
                    found_entries.append(entry.strip())
            
            print("\n--- RESULTADOS DE LA BÚSQUEDA ---")
            
            if found_entries:
                for match in found_entries:
                    print(f"🔗 {match}")
            else:
                print(f"❌ Ninguna entrada coincide con la palabra clave: '{palabra_clave}'")
                
    except FileNotFoundError:
        print("🤷‍♂️ Ningún archivo encontrado. Añade una entrada para poder buscar.")


# =============================================================================
# FUNCIÓN: MENÚ PRINCIPAL Y BUCLE DE EJECUCIÓN
# =============================================================================

def menu_principal():
    """Muestra el menú de opciones y maneja la interacción del usuario."""
    
    while True:
        # 1. Mostrar las opciones del menú
        print("\n" + "="*30)
        print("  REGISTRADOR DE NOTAS DIARIO")
        print("="*30)
        print("1. Añadir nueva entrada")
        print("2. Ver todas las entradas")
        print("3. Buscar entrada por palabra clave")
        print("4. Salir")
        print("-" * 30)

        # 2. Capturar la elección del usuario
        opcion = input("Elige una opción (1-4): ")

        # 3. Procesar la elección
        if opcion == '1':
            añadir_nota()
        elif opcion == '2':
            ver_notas()
        elif opcion == '3':
            buscar_entradas()
        elif opcion == '4':
            print("👋 Gracias por usar el Diario. ¡Hasta pronto!")
            break # Sale del bucle While y termina el programa
        else:
            print("⚠️ Opción no válida. Por favor, elige un número del 1 al 4.")

# 4. Iniciar la aplicación
if __name__ == "__main__":
    menu_principal()