# =============================================================================
# CLASE: BankAccount (Encapsulación de datos sensibles)
# =============================================================================

class BankAccount:
    """
    Representa una cuenta bancaria individual. Los datos sensibles (PIN y saldo) 
    están protegidos contra la modificación directa.
    """
    
    def __init__(self, account_number, pin, balance = 0):
        # Atributo Público: El número de cuenta no es sensible y se puede exponer.
        self.account_number = account_number
        
        # Atributo Privado ('__'): Utilizado para datos sensibles (PIN). 
        # Esto previene que el PIN sea accedido o modificado directamente desde fuera.
        self.__pin = pin
        
        # Atributo Privado ('__'): Utilizado para el saldo. Sólo se puede cambiar 
        # a través de los métodos controlados (deposit, withdraw).
        self.__balance = balance

    # --- MÉTODOS DE ACCESO Y MODIFICACIÓN CONTROLADA ---

    def validate_pin(self, entered_pin):
        """Método de verificación: Es el único punto para comparar el PIN privado."""
        return entered_pin == self.__pin
    
    def check_balance(self):
        """Método de lectura (Getter implícito): Permite ver el saldo sin modificarlo."""
        # Accede al atributo privado __balance desde dentro de la clase.
        print(f"Current Balance: ${self.__balance:.2f}")

    def deposit(self, amount):
        """Método de modificación (Setter implícito): Incluye validación de entrada."""
        try:
            amount = float(amount)
        except ValueError:
            print("❌ Invalid deposit amount.")
            return

        if amount > 0:
            # Modificación controlada: Solo se actualiza si pasa la validación.
            self.__balance += amount
            print(f"✅ Deposited ${amount:.2f}. New balance ${self.__balance:.2f}")
        else:
            print("❌ Invalid deposit amount. Must be positive.")


    def withdraw(self, amount):
        """Método de modificación: Incluye validación de fondos y cantidad."""
        try:
            amount = float(amount)
        except ValueError:
            print("❌ Invalid withdrawal amount.")
            return

        if amount <= 0:
            print("❌ Invalid withdrawal amount. Must be positive.")
        elif amount > self.__balance:
            # Validación 1: Fondos insuficientes.
            print("❌ Insufficient funds.")
        else:
            # Modificación controlada.
            self.__balance -= amount
            print(f"✅ Withdrew ${amount:.2f}. New Balance: ${self.__balance:.2f}")

    def change_pin(self, old_pin, new_pin):
        """Método de modificación: Permite cambiar el PIN con doble verificación y validación."""
        
        # Validación 1: Verifica el PIN antiguo usando el método de verificación.
        # Validación 2: Asegura que el nuevo PIN sea de 4 dígitos y solo números.
        if self.validate_pin(old_pin) and len(new_pin) == 4 and new_pin.isdigit():
            # Modificación controlada del atributo privado __pin.
            self.__pin = new_pin
            print("✅ PIN changed successfully.")
        else:
            print("❌ Failed to change PIN. Check old PIN or new PIN format (must be 4 digits).")

# =============================================================================
# CLASE: ATM (Composición y Control del Flujo)
# =============================================================================

class ATM:
    """
    Representa la máquina ATM. Utiliza objetos BankAccount (Composición).
    Esta clase maneja el menú, la autenticación y la gestión de cuentas.
    """
    def __init__(self):
        # Diccionario para almacenar objetos BankAccount, usando el número de cuenta como clave.
        self.accounts = {} 

    def create_account(self):
        """Crea una nueva instancia de BankAccount y la almacena en el diccionario."""
        account_number = input("Enter account number: ")     
        pin = input("Set a 4-digit PIN: ")
        
        if len(pin) == 4 and pin.isdigit():
            # Crea una instancia de BankAccount y la almacena.
            self.accounts[account_number] = BankAccount(account_number, pin)
            print("✅ Account created successfully!")
        else:
            print("❌ Invalid PIN. Must be 4 digits.")

    def authenticate_account(self):
        """Busca y verifica la cuenta y el PIN antes de acceder al menú de cuenta."""
        account_number = input("Enter account number: ")
        pin = input("Enter PIN: ")

        # .get() busca la cuenta. Si no existe, devuelve None.
        account = self.accounts.get(account_number)
        
        # Verifica si la cuenta existe Y si el PIN es válido (usando el método validate_pin).
        if account and account.validate_pin(pin):
            print("✅ Authentication successful.")
            # Si tiene éxito, llama al menú de cuenta, pasándole el objeto 'account'
            # para que pueda interactuar con sus métodos.
            self.account_menu(account)
        else:
            print("❌ Invalid account number or PIN.")

    def account_menu(self, account):
        """
        Menú de operaciones del ATM. Toma el objeto BankAccount autenticado 
        como argumento para interactuar con él.
        """
        while True:
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Change PIN")
            print("5. Exit")
            choice = input("Choose an option (1-5): ").strip()
            
            # Llama a los métodos del objeto BankAccount que se pasó como argumento.
            if choice == '1':
                account.check_balance()
            elif choice == '2':
                try:
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)
                except ValueError:
                    print("❌ Input must be a number.")
            elif choice == '3':
                try:
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)
                except ValueError:
                    print("❌ Input must be a number.")
            elif choice == '4':
                old_pin = input("Enter current PIN: ")
                new_pin = input("Enter new 4-digit PIN: ")
                account.change_pin(old_pin, new_pin)
            elif choice == '5':
                print("Exiting account menu.")
                break
            else:
                print("❌ Invalid choice. Please try again.")
        
    def main_menu(self):
        """Bucle principal de la aplicación ATM."""
        while True:
            print("\n--- ATM Main Menu ---")
            print("1. Create Account")
            print("2. Access Account")
            print("3. Exit")
            choice = input("Choose an option (1-3): ").strip()
            
            # Las opciones llaman a otros métodos de la clase ATM (usando self).
            if choice == '1':
                self.create_account()
            elif choice == '2':
                self.authenticate_account()
            elif choice == '3':
                print("👋 Exiting ATM. Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please try again.")

# =============================================================================
# INICIO DEL PROGRAMA
# =============================================================================

if __name__ == "__main__":
    # Creamos una instancia del ATM para iniciar el sistema.
    atm_machine = ATM()
    # Ejecutamos el bucle principal.
    atm_machine.main_menu()