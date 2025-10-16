import random # No usado en este código, pero se podría usar para IDs.
import string # No usado en este código.

# =============================================================================
# TEORÍA DE POO: CLASES Y OBJETOS (Car y Dog)
# =============================================================================

class Car:
    # Constructor (__init__): Se llama al crear un nuevo objeto (instancia).
    # Define los atributos iniciales que tendrá el objeto.
    def __init__(self, brand, model):
        # Atributos (Variables de instancia):
        self.brand = brand  # Guarda la marca del coche.
        self.model = model  # Guarda el modelo del coche.

    # Método (Función de instancia): Define un comportamiento del objeto.
    def display_info(self):
        print(f"Este es un {self.brand} {self.model}.")


# Creando objetos (Instanciación):
my_car = Car("Tesla", "Model 3")
my_car.display_info()   # Llamada al método.

your_car = Car("Honda", "Accord")
your_car.display_info() # Llamada al método.


class Dog:
    def __init__(self, name, breed):
        self.name = name  # Atributo: nombre del perro.
        self.breed = breed # Atributo: raza del perro.

    def bark(self):
        # El método accede al atributo 'name' de esa instancia específica.
        print(f"{self.name} está ladrando")


# Creando objetos
dog1 = Dog("Ducky", "Bodeguero")
dog2 = Dog("Max", "Bulldog")

dog1.bark() # Salida: Ducky está ladrando
dog2.bark() # Salida: Max está ladrando


# =============================================================================
# SIMULADOR DE CUENTA BANCARIA
# =============================================================================

class BankAccount:
    """
    Representa una cuenta bancaria con funcionalidades básicas.
    """
    
    # Constructor (__init__): Inicializa una nueva cuenta.
    def __init__(self, account_holder, initial_balance=0):
        # Atributo: Nombre del titular de la cuenta.
        self.account_holder = account_holder
        # Atributo: Saldo actual de la cuenta. Por defecto es 0 si no se da un valor.
        self.balance = initial_balance 

    # --- Métodos de Transacción ---

    # Método: Depositar Dinero
    def deposit(self, amount):
        """Añade una cantidad al saldo si es positiva."""
        if amount > 0:
            # Actualiza el saldo (self.balance = self.balance + amount)
            self.balance += amount
            print(f"✅ Depositado ${amount}. Nuevo saldo: ${self.balance}")
        else:
            print("❌ Cantidad de depósito no válida. La cantidad debe ser mayor que 0.")

    # Método: Retirar Dinero
    def withdraw(self, amount):
        """Resta una cantidad del saldo si es positiva y hay fondos suficientes."""
        # Se verifica que la cantidad sea > 0 Y que no exceda el saldo actual.
        if amount > 0 and amount <= self.balance:
            # Actualiza el saldo (self.balance = self.balance - amount)
            self.balance -= amount
            print(f"✅ Retirado ${amount}. Nuevo saldo: ${self.balance}")
        else:
            print("❌ Cantidad de retiro no válida o fondos insuficientes.")

    # Método: Mostrar Detalles de la Cuenta
    def show_details(self):
        """Muestra el nombre del titular y el saldo actual de la cuenta."""
        print("\n--- Detalles de la Cuenta ---")
        print(f"👤 Titular: {self.account_holder}")
        print(f"💰 Saldo Actual: ${self.balance}")


# =============================================================================
# PROGRAMA PRINCIPAL (GESTIÓN DE CUENTAS)
# =============================================================================

# Diccionario global para almacenar todas las cuentas creadas.
# La clave es el nombre del titular y el valor es el objeto BankAccount.
accounts = {} 

def create_account():
    """Permite al usuario crear una nueva cuenta bancaria."""
    # 1. Pide el nombre del titular.
    name = input("Introduce el nombre del titular: ").strip()
    
    # 2. Pide el depósito inicial y lo convierte a número flotante.
    try:
        initial_deposit = float(input("Introduce el monto del depósito inicial: "))
    except ValueError:
        print("❌ Monto no válido. La cuenta no se pudo crear.")
        return
        
    # 3. Crea una nueva instancia (objeto) de BankAccount.
    account = BankAccount(name, initial_deposit)
    
    # 4. Almacena el objeto en el diccionario 'accounts' usando el nombre como clave.
    accounts[name] = account
    print("✅ Cuenta creada con éxito!")


def access_account():
    """Permite al usuario acceder a una cuenta existente y realizar operaciones."""
    
    name = input("Introduce tu nombre para acceder a la cuenta: ").strip()
    
    # 1. Verifica si el nombre existe como clave en el diccionario 'accounts'.
    if name in accounts:
        # Recupera el objeto BankAccount asociado al nombre.
        account = accounts[name]
        print(f"\n👋 ¡Bienvenido/a, {name}!")
        
        # Inicia el bucle de operaciones para la cuenta accedida.
        account_menu(account)
        
    else:
        print(f"❌ Cuenta no encontrada para el titular: {name}.")


def account_menu(account):
    """Maneja las operaciones (depositar, retirar, ver saldo) para una cuenta específica."""
    while True:
        print("\n--- Opciones de Cuenta ---")
        print("1. Depositar dinero")
        print("2. Retirar dinero")
        print("3. Mostrar detalles/saldo")
        print("4. Cerrar sesión")
        
        choice = input("Elige una opción (1-4): ")
        
        if choice == '1':
            try:
                amount = float(input("Monto a depositar: "))
                account.deposit(amount)
            except ValueError:
                print("❌ Monto no válido.")
        
        elif choice == '2':
            try:
                amount = float(input("Monto a retirar: "))
                account.withdraw(amount)
            except ValueError:
                print("❌ Monto no válido.")
                
        elif choice == '3':
            account.show_details()
            
        elif choice == '4':
            print(f"🚪 Sesión cerrada para {account.account_holder}.")
            break # Sale del menú de la cuenta.
            
        else:
            print("⚠️ Opción no válida.")


def main_menu():
    """Bucle principal de la aplicación."""
    while True:
        print("\n\n--- MENÚ PRINCIPAL DEL BANCO ---")
        print("1. Crear nueva cuenta")
        print("2. Acceder a cuenta existente")
        print("3. Salir")
        
        choice = input("Elige una opción (1-3): ")
        
        if choice == '1':
            create_account()
        elif choice == '2':
            access_account()
        elif choice == '3':
            print("👋 Gracias por usar el simulador. ¡Adiós!")
            break
        else:
            print("⚠️ Opción no válida.")


# Inicio de la aplicación
if __name__ == "__main__":
    main_menu()