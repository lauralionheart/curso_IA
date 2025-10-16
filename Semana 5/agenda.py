#Crear una agenda de contactos, donde puedes crear, editar o eliminar

contactos = {}

#Menú principal
def menu_principal():
    print("--- Menú de contactos ---")
    print("1. Agregar contacto")
    print("2. Ver contactos")
    print("3. Buscar contacto")
    print("4. Editar contacto")
    print("5. Eliminar contacto")
    print("6. Salir")
    
#Agregar contacto

def añadir_contacto():
    nombre = input("Introduce el nombre: ")    
    phone = input("Introduce el número de telefono: ")    
    email = input("Introduce el email: ")  
    contactos[nombre] = {"phone":phone, "email":email} 
    print(f"El contacto {nombre} ha sido añadido a tu lista de contactos")

#ver contactos
def ver_contactos():
    if contactos:
        print("--- Lista de contactos ---")
        for nombre,detalles in contactos.items():
            print(f"Nombre: {nombre}")
            print(f"Telefono: {detalles["phone"]}") 
            print(f"Email: {detalles["email"]}") 
            print("\n") 
    else:
        print("Tu lista de contactos está vacía")     


#buscar contacto

def buscar_contacto():
    nombre = input("Ingresa el nombre que quieres buscar: ")
    if nombre in contactos:
        print(f"---- Detalles de contacto para {nombre} ----")
        print(f"Nombre: {nombre}")
        print(f"Telefono: {contactos[nombre]["phone"]}") 
        print(f"Email: {contactos[nombre]["email"]}") 
    else:
        print(f"No se ha encontrado el contacto {nombre}")    

#editar contacto

def editar_contacto():
    nombre = input("Introduce el nombre del contacto que quieras editar: ")
    if nombre in contactos:
        phone = input("Introduce un nuevo numero de telefono: ")
        email = input("Introduce un nuevo email: ")
        contactos[nombre] = {"phone": phone, "email": email}
        print("Contacto editado con exito!")
    else:
        print(f"No se ha encontrado el contacto {nombre}")    


def eliminar_contacto():
    nombre = input("Introduce el nombre del contacto que quieras eliminar: ")
    if nombre in contactos:
        del contactos[nombre]
        print("Contacto eliminado con éxito")
    else:
        print(f"No se ha encontrado el contacto {nombre}")    


while True:

    menu_principal()
    opcion = input("Introduce tu opcion (1-6): ")
    if opcion == "1":
        añadir_contacto()
    elif opcion == "2":
        ver_contactos()
    elif opcion == "3":
        buscar_contacto()
    elif opcion == "4":
        editar_contacto()
    elif opcion == "5":
        eliminar_contacto()
    elif opcion == "6":
        break            
    else: 
        print("Introduce una opción válida")
        

