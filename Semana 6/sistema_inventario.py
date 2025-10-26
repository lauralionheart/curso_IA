# Lista global: Almacena las instancias (objetos) de la clase Inventory.
products = []

# =============================================================================
# CLASE: Inventory
# =============================================================================

class Inventory:
    # Atributo de Clase: Pertenece a la clase en general, no a una instancia específica.
    # Es compartido por todos los objetos y es la variable que queremos rastrear globalmente.
    total_items = 0

    # Constructor (__init__): Se llama al crear un producto (instancia).
    def __init__(self, product_name, price, quantity):
        # Atributos de Instancia (self): Datos específicos de CADA producto.
        self.product_name = product_name
        self.price = price
        self.quantity = quantity
        
        # Actualiza el Atributo de Clase directamente.
        Inventory.total_items += quantity 
        
    # --- MÉTODOS DE INSTANCIA (Usan 'self') ---
        
    def show_product_details(self):
        """Muestra detalles de un producto específico (usa self.attribute)."""
        print("\n--- Product Details ---")
        print(f"Product Name: {self.product_name}")
        print(f"Price: ${self.price:.2f}")
        print(f"Quantity: {self.quantity}")

    def sell_product(self, amount):
        """Modifica el estado de la instancia (self.quantity) y el estado de la clase (Inventory.total_items)."""
        if amount <= self.quantity:
            self.quantity -= amount
            Inventory.total_items -= amount # Actualización necesaria en el atributo de clase
            print(f"✅ {amount} {self.product_name}(s) sold.")
        else:
            print(f"❌ Insufficient stock to sell {amount} {self.product_name}(s).")

    # --- MÉTODO ESTÁTICO (@staticmethod) ---
    
    @staticmethod
    def calculate_discount(price, discount_percentage):
        """
        Método Estático: Es una función de utilidad relacionada con la clase,
        pero NO necesita acceder ni a la instancia (self) ni a la clase (cls).
        Solo opera con los argumentos que recibe.
        """
        # Se comporta como una función normal, agrupada aquí por organización lógica.
        return price * (1 - discount_percentage / 100)
    
    # --- MÉTODO DE CLASE (@classmethod) ---
    
    @classmethod
    def show_total_items(cls):
        """
        Método de Clase: Necesita acceder o modificar un atributo de la clase.
        Recibe la CLASE misma ('cls') como primer argumento.
        """
        # Usa 'cls.total_items' para acceder y mostrar el atributo de CLASE compartido.
        print(f"\nTotal items in inventory: {cls.total_items}")


# =============================================================================
# FUNCIONES DEL PROGRAMA PRINCIPAL
# =============================================================================

def add_product():
    """Crea una nueva instancia de Inventory y la añade a la lista global."""
    try:
        product_name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))
    except ValueError:
        print("❌ Error: Precio o cantidad deben ser números.")
        return
        
    product = Inventory(product_name, price, quantity)
    products.append(product)
    print(f"✨ Product '{product_name}' added to inventory.")

def view_products():
    """Itera sobre la lista de objetos y llama al método de instancia show_product_details."""
    print("\n--- Inventory ---")
    if not products:
        print("No products in inventory")
    for product in products:
        product.show_product_details()

def sell_product():
    """Busca y vende un producto usando el método de instancia sell_product."""
    product_name = input("Enter the product name to sell: ")
    
    for product in products:
        if product.product_name == product_name:
            try:
                amount = int(input("How many items you want to sell?: "))
                # Llama al MÉTODO DE INSTANCIA del objeto encontrado.
                product.sell_product(amount)
                break
            except ValueError:
                print("❌ Cantidad ingresada no válida.")
                return
    
    # El 'else' del bucle for: se ejecuta solo si el bucle termina sin encontrar 'break'.
    else:
        print("❌ Product not found in inventory") 

def discount_price():
    """
    Función que utiliza el MÉTODO ESTÁTICO calculate_discount.
    No necesitamos crear un objeto Inventory para usarlo; solo usamos la clase.
    """
    try:
        price = float(input("Enter price: "))
        discount_percentage = float(input("Enter discount percentage: "))
        
        # Llamada al MÉTODO ESTÁTICO a través del nombre de la clase.
        discounted_price = Inventory.calculate_discount(price, discount_percentage)
        print(f"💰 Discounted price: ${discounted_price:.2f}")
    except ValueError:
        print("❌ Error: Los valores ingresados deben ser números.")

# =============================================================================
# MENÚ PRINCIPAL
# =============================================================================

while True:
    print("\n--- Inventory Management System ---")
    print("1. Add Product")
    print("2. View Products")
    print("3. Sell Product")
    print("4. Calculate Discounted Price")
    print("5. Show Total Items in Inventory")
    print("6. Exit")
    print("-" * 37)
    
    choice = input("Enter your choice (1-6): ").strip()
    
    if choice == '1':
        add_product()
    elif choice == '2':
        view_products()
    elif choice == '3':
        sell_product()
    elif choice == '4':
        discount_price()
    elif choice == '5':
        # Llamada al MÉTODO DE CLASE a través del nombre de la clase.
        Inventory.show_total_items()
    elif choice == '6':
        print("👋 Exiting the system. Goodbye!")
        break
    else:
        print("⚠️ Invalid choice. Please try again.")