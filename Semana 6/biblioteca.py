# =============================================================================
# POO AVANZADA: ENCAPSULACIÓN, MÉTODOS DE CLASE Y ESTÁTICOS
# =============================================================================

# --- CLASE: ACCOUNT (Encapsulación y Validación) ---
class Account:
    """
    Simula una cuenta bancaria, utilizando encapsulación para proteger el saldo.
    """
    
    # Constructor (__init__): Inicializa un nuevo objeto (instancia).
    def __init__(self, owner, balance=0):
        self.owner = owner          # Atributo público: nombre del titular.
        # Atributo "privado": Usamos un guion bajo (_) para indicar que
        # este atributo (el saldo) NO debe modificarse directamente desde fuera
        # de la clase. Es una convención para forzar el uso de los métodos.
        self._balance = balance

    # Método: Deposit (Escritura controlada)
    def deposit(self, amount):
        """Añade una cantidad al saldo, validando que sea positiva."""
        if amount > 0:
            # Acceso controlado: Modifica el atributo _balance.
            self._balance += amount
            print(f"✅ Depositado ${amount}. Nuevo saldo: ${self._balance}")
        else:
            # Validación: Rechaza montos inválidos.
            print("❌ Cantidad de depósito no válida.")

    # Método: Withdraw (Escritura controlada y Validación de fondos)
    def withdraw(self, amount):
        """Resta una cantidad del saldo, validando fondos suficientes y cantidad positiva."""
        # Validación de fondos: Verifica que el monto sea positivo Y menor o igual al saldo.
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"✅ Retirado ${amount}. Nuevo saldo: ${self._balance}")
        else:
            # Mensaje genérico para mantener la seguridad (no revela si el problema es la cantidad o el saldo).
            print("❌ Cantidad de retiro no válida o fondos insuficientes.")


# --- CLASE: UTILITY (Métodos de Clase y Estáticos) ---
class Utility:
    """
    Clase de utilidad que contiene funciones relacionadas con la aplicación 
    pero que no dependen de una instancia específica.
    """
    # Atributo de Clase: Compartido por todas las instancias y accesible por @classmethod.
    app_version = "1.0" 

    @classmethod
    def get_version(cls):
        """
        Método de Clase: Accede a atributos que pertenecen a la clase misma.
        Recibe 'cls' (la clase) automáticamente como primer argumento.
        """
        # cls.app_version accede al atributo 'app_version' definido arriba.
        print(f"Versión de la Aplicación: {cls.app_version}")

    @staticmethod
    def greet():
        """
        Método Estático: Es una función normal que vive en la clase por motivos de 
        organización. No recibe ni 'self' ni 'cls'.
        """
        # No necesita acceder a ningún atributo del objeto o de la clase.
        print("👋 ¡Hola! Bienvenido a la aplicación.")

# =============================================================================
# EJEMPLO DE USO
# =============================================================================

print("\n--- EJEMPLO 1: MÉTODOS DE CLASE Y ESTÁTICOS ---")

# Llamada al método de CLASE (get_version) usando el nombre de la CLASE.
Utility.get_version()

# Llamada al método ESTÁTICO (greet) usando el nombre de la CLASE.
Utility.greet()


print("\n--- EJEMPLO 2: ENCAPSULACIÓN (CLASE ACCOUNT) ---")

# 1. Crear una nueva cuenta (instancia)
my_account = Account("Juan Perez", 1000)

# 2. Operaciones controladas (Uso de métodos)
my_account.deposit(500)  # ✅ Válido: Se depositan 500.
my_account.withdraw(200) # ✅ Válido: Se retiran 200.

# 3. Intentos de violación de la validación
my_account.deposit(-50) # ❌ Inválido: Muestra el error definido en el método deposit().
my_account.withdraw(2000) # ❌ Inválido: Muestra el error por fondos insuficientes.




# =============================================================================
# SISTEMA DE GESTION DE BIBLIOTECA
# =============================================================================

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def display_info(self):
        status = "Available" if not self.is_borrowed else "Borrowed"
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Status: {status}")

class Library:
    def __init__(self):
        self.books = []   


    def add_book(self,title,author):
        new_book = Book(title,author)
        self.books.append(new_book)    
        print(f"Book {title} by {author} added to the library")

    def view_books(self):
        
        if not self.books:
            print("No books in the library")
        else:    
            print("\n--- Library Catalog ---")
            for book in self.books:
                book.display_info()    

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and not book.is_borrowed:
                book.is_borrowed = True
                print(f"Book {title} has been borrowed. Enjoy Reading!") 
                return
            else:
                print(f"Book {title} is not available for borrowing")      


    def return_book(self, title):
        for book in self.books:
            if book.title == title and book.is_borrowed:
                book.is_borrowed = False
                print(f"Book {title} has been returned")
                return
        print(f"Book {title} no está en la libreria")

    #programa principal


library = Library()

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        library.add_book(title,author)
    elif choice == "2":
        library.view_books()
    elif choice == "3":
        title = input("Enter book title to borrow: ").strip()
        library.borrow_book(title)
    elif choice == "4":
        title = input("Enter book title to return: ").strip()
        library.return_book(title)
    elif choice == "5":
        print("Exiting the system. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")            