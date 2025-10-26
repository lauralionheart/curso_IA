# =============================================================================
# CLASE: UserProfile (Demostración de Encapsulación)
# =============================================================================

class UserProfile:
    """
    Representa un perfil de usuario. Utiliza convenciones de Python 
    para proteger los datos sensibles (email y password).
    """
    
    # Constructor (__init__): Inicializa el objeto.
    def __init__(self, username, email, password):
        # 1. Atributo Público: Acceso directo permitido.
        self.username = username
        
        # 2. Atributo Protegido (Convención '_'): Solo un guion bajo. 
        #    Sugiere que solo debe accederse desde métodos de la clase o subclases.
        self._email = email
        
        # 3. Atributo Privado (Convención '__'): Doble guion bajo. 
        #    Python "oculta" ligeramente este atributo (Name Mangling) para 
        #    desalentar fuertemente el acceso directo desde fuera.
        self.__password = None 
        
        # Llamamos al setter para aplicar la validación inmediatamente al crear el usuario.
        self.set_password(password)

    # -------------------------------------------------------------------------
    # MÉTODOS DE ACCESO CONTROLADO (GETTERS Y SETTERS)
    # -------------------------------------------------------------------------

    # Getter (Email): Permite obtener el valor del atributo _email.
    def get_email(self):
        """Devuelve el email protegido (_email)."""
        return self._email
    
    # Setter (Email): Permite modificar el email de forma controlada.
    def set_email(self, new_email):
        """Valida el nuevo email antes de actualizar el atributo _email."""
        # Validación: Comprueba un formato básico (contiene '@' y '.').
        if "@" in new_email and "." in new_email:
            self._email = new_email # Modifica el atributo protegido.
            print("✅ Email actualizado correctamente.")
        else:
            # La validación falla: No se modifica el atributo.
            print("❌ Formato de email inválido.")
            
    # Setter (Password): Controla la asignación de la contraseña.
    def set_password(self, new_password):
        """Valida la nueva contraseña antes de actualizar el atributo __password."""
        # Validación: Comprueba la longitud mínima.
        if len(new_password) < 6:
            # La validación falla: No se modifica el atributo privado.
            print("❌ La contraseña debe tener al menos 6 caracteres.")
        else:
            # Modifica el atributo privado __password.
            self.__password = new_password 
            print("✅ Contraseña establecida correctamente.")

    # Método de utilidad para mostrar la información del perfil.
    def display_profile(self):
        """Muestra los detalles del usuario, incluyendo los atributos protegidos."""
        print("\n--- Perfil de Usuario ---")
        print(f"Username: {self.username}")
        # El email es 'protegido' pero se accede dentro de la clase.
        print(f"Email: {self._email}")
        # La contraseña es 'privada' y se accede dentro de la clase.
        print(f"Password (Interno): {self.__password}")


# =============================================================================
# PROGRAMA PRINCIPAL Y FUNCIONES DE GESTIÓN
# =============================================================================

# Lista global para almacenar los objetos UserProfile.
users = [] 

def create_user():
    """Función para crear una nueva instancia de UserProfile."""
    username = input("Introduce el nombre de usuario: ")
    email = input("Introduce el email: ")
    password = input("Introduce la contraseña: ")
    
    # Se crea el objeto, y la validación de contraseña se ejecuta automáticamente
    # a través del constructor __init__ y el setter set_password.
    user = UserProfile(username, email, password)
    users.append(user)
    print(f"✨ Usuario '{username}' creado exitosamente.")

def view_profiles():
    """Muestra los perfiles de todos los usuarios registrados."""
    if not users:
        print("🤷‍♂️ No se encontraron usuarios.")
    else:
        for user in users:
            # Llama al método display_profile del objeto.
            user.display_profile()

def update_email():
    """Busca un usuario por nombre y actualiza su email usando el setter."""
    username = input("Introduce el nombre de usuario para actualizar el email: ")
    
    for user in users:
        if user.username == username:
            new_email = input("Introduce el nuevo email: ")
            # Usamos el SETTER para garantizar que el nuevo email sea válido.
            user.set_email(new_email) 
            return # Termina la función una vez que se encuentra y actualiza el usuario.
            
    print(f"❌ Usuario '{username}' no encontrado.")
    
# =============================================================================
# MENÚ PRINCIPAL
# =============================================================================

while True:
    print("\n--- Gestión de Perfiles de Usuario ---")
    print("1. Crear Usuario")
    print("2. Ver Perfiles")
    print("3. Actualizar Email")
    print("4. Salir")
    print("-" * 37)
    
    choice = input("Elige una opción (1-4): ").strip()
    
    if choice == '1':
        create_user()
    elif choice == '2':
        view_profiles()
    elif choice == '3':
        update_email()
    elif choice == '4':
        print("👋 Saliendo del programa. ¡Adiós!")
        break
    else:
        print("⚠️ Opción no válida. Por favor, intenta de nuevo.")