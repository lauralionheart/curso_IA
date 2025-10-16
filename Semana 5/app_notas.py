#App notas

FILE_NAME = "myNotes.txt"

#Menu de opciones
def showMenu():
    print("\n--- App de Notas ---")
    print("1. Añadir una nueva nota")
    print("2. Ver todas las notas")
    print("3. Eliminar todas las notas")
    print("4. Salir")


def añadirNota():
    input_usuario = input("Introduce la nota que quieras añadir: ")
    with open(FILE_NAME, "a") as file:
        file.write(input_usuario + "\n")
    print("Nota añadida con éxito")


def verTodo():
    try:
        with open(FILE_NAME,"r") as file:
            content = file.read()
            if content:
                print("\n--- Todas las notas ---")
                print(content)
            else:
                print("No hay ninguna nota")
    except FileNotFoundError:
        print("No se han encontrado notas")


def eliminarNotas():
    confirm = input("¿Estás seguro de que quieres eliminar todas las notas?(Y/N): ")
    if confirm.lower() == "y":
        with open(FILE_NAME,"w") as file:
            pass
        print("Todas las notas han sido eliminadas")
    else:
        print("Eliminación cancelada")

while True:
    showMenu()  
    eleccion = input("Elige una opción (1-4): ")
    if eleccion == "1":
        añadirNota()
    elif eleccion == "2":
        verTodo()  
    elif eleccion == "3":
        eliminarNotas()
    elif eleccion == "4":
        print("Saliendo de la aplicación...")
        break
    else:
        print("Opción no válida, por favor elige una opción del 1 al 4")          





            