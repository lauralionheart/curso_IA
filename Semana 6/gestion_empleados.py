# Lista global: Almacena todos los objetos de empleados creados (base, gerentes, desarrolladores).
employees = []

# =============================================================================
# CLASE BASE: EMPLOYEE
# =============================================================================

class Employee:
    """
    Clase BASE (PADRE) para cualquier persona empleada. Define atributos y 
    comportamientos que serán heredados por todas las clases hijas.
    """
    
    # Constructor (__init__): Define los atributos comunes a todos.
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display_info(self):
        """Método BASE para mostrar información."""
        print("\n--- Detalles del Empleado ---")
        print(f"Nombre: {self.name}")
        print(f"ID del Empleado: {self.emp_id}")
        print(f"Salario: ${self.salary}")

    def calculate_bonus(self):
        """Método BASE para calcular el bono (10% del salario)."""
        return self.salary * 0.1

# =============================================================================
# CLASE DERIVADA 1: MANAGER (Gerente)
# =============================================================================

# Manager(Employee) indica HERENCIA: Manager es la clase HIJA de Employee.
class Manager(Employee):
    """
    Clase DERIVADA (HIJA): Hereda de Employee y añade lógica y atributos específicos.
    """
    
    # Constructor: Debe aceptar sus atributos Y los del padre.
    def __init__(self, name, emp_id, salary, department):
        # FUNCIÓN super(): Llama al método __init__ del padre (Employee) 
        # para inicializar 'name', 'emp_id' y 'salary', evitando código duplicado.
        super().__init__(name, emp_id, salary)
        
        # Atributo propio: Atributo específico de los gerentes.
        self.department = department

    # Sobreescritura de Método (Override): Extiende el método del padre.
    def display_info(self):
        # Llama a la versión del padre (super().display_info()) para mostrar la info base.
        super().display_info()
        # Añade la información específica del Gerente.
        print(f"Departamento: {self.department}")

    # Sobreescritura de Método: Reemplaza completamente la lógica del padre.
    def calculate_bonus(self):
        # El gerente tiene una lógica de bono diferente (20%).
        return self.salary * 0.2

# =============================================================================
# CLASE DERIVADA 2: DEVELOPER (Desarrollador)
# =============================================================================

class Developer(Employee):
    """
    Clase DERIVADA (HIJA): Hereda de Employee y añade el lenguaje de programación.
    """
    
    def __init__(self, name, emp_id, salary, programming_language):
        # super(): Llama al constructor del padre.
        super().__init__(name, emp_id, salary)
        self.programming_language = programming_language

    # Sobreescritura de Método
    def display_info(self):
        super().display_info()
        print(f"Lenguaje de Programación: {self.programming_language}")
        
    # Nota: Como calculate_bonus no se sobreescribe, hereda y usa la versión del 
    #       padre (Employee), que es un bono del 10%.


# =============================================================================
# FUNCIONES DEL SISTEMA
# =============================================================================

def add_employee():
    """Recoge datos del usuario y crea un objeto del tipo correcto."""
    # ... (código de recogida de datos e if/elif/else para la creación de objetos)
    print("\n--- Elegir Tipo de Empleado ---")
    print("1. Empleado Regular")
    print("2. Gerente")
    print("3. Desarrollador")
    
    try:
        choice = int(input("Introduce tu elección (1-3): ").strip())
    except ValueError:
        print("❌ Elección no válida. Introduce un número.")
        return

    name = input("Introduce el Nombre del Empleado: ").strip()
    emp_id = input("Introduce el ID del Empleado: ").strip()
    try:
        salary = float(input("Introduce el Salario del Empleado: ").strip())
    except ValueError:
        print("❌ Salario no válido. Debe ser un número.")
        return

    # La creación del objeto: Aquí se manifiesta la herencia.
    if choice == 1:
        employees.append(Employee(name, emp_id, salary))
        print(f"✅ Empleado '{name}' (Regular) añadido.")
    elif choice == 2:
        department = input("Introduce el Departamento: ").strip()
        employees.append(Manager(name, emp_id, salary, department))
        print(f"✅ Gerente '{name}' añadido.")
    elif choice == 3:
        programming_language = input("Introduce el Lenguaje de Programación: ").strip()
        employees.append(Developer(name, emp_id, salary, programming_language))
        print(f"✅ Desarrollador '{name}' añadido.")
    else:
        print("⚠️ Elección de tipo de empleado fuera de rango (1-3).")


def display_all_employees():
    """
    Muestra la información de todos los empleados. 
    Demuestra el POLIMORFISMO.
    """
    print("\n--- Listado de Todos los Empleados ---")
    
    if not employees:
        print("📝 La lista de empleados está vacía.")
        return
        
    for emp in employees:
        # 1. POLIMORFISMO: Aunque llamamos a 'emp.display_info()' y 'emp.calculate_bonus()',
        #    Python sabe qué versión de ese método ejecutar (Manager, Developer o Employee)
        #    basándose en la clase real del objeto 'emp'.
        emp.display_info()
        
        bonus = emp.calculate_bonus()
        
        # 2. Explicación de emp.__class__.__name__:
        #    - emp.__class__: Accede al objeto que representa la clase real del objeto (ej. <class '__main__.Manager'>).
        #    - .__name__: Extrae el nombre de esa clase como una cadena de texto (ej. "Manager").
        #    Esto se usa para mostrar de qué tipo de empleado es el bono que se está viendo.
        print(f"Tipo: {emp.__class__.__name__}") 
        print(f"Bono Calculado: ${bonus:.2f}")
        print("-" * 30)

# =============================================================================
# MENÚ PRINCIPAL
# =============================================================================

def main_menu():
    while True:
        print("\n=== Sistema de Gestión de Empleados ===")
        print("1. Añadir Empleado")
        print("2. Mostrar Todos los Empleados")
        print("3. Salir")
        print("-" * 37)
        
        try:
            choice = int(input("Introduce tu elección (1-3): ").strip())
        except ValueError:
            print("❌ Entrada no válida. Por favor, introduce un número.")
            continue

        if choice == 1:
            add_employee()
        elif choice == 2:
            display_all_employees()
        elif choice == 3:
            print("👋 Saliendo del programa.")
            break
        else:
            print("⚠️ Opción no válida.")

if __name__ == "__main__":
    main_menu()