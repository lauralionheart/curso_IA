# BASE CLASS: La clase Animal es la clase PADRE de la que heredarán todas las demás.
class Animal:
    """Clase base. Define un comportamiento común (make_sound) que será especializado."""
    def make_sound(self):
        # El método make_sound() en la clase padre es la IMPLEMENTACIÓN POR DEFECTO.
        # En este contexto, 'self' representa la instancia de Animal (el objeto genérico) que está llamando al método.
        print("Some generic animal sound")

# DERIVED CLASS: Dog(Animal) indica que Dog HEREDA de Animal.
class Dog(Animal):
    """Clase derivada (hija). Hereda de Animal."""
    def make_sound(self):
        # Sobreescritura (Override): Esta versión reemplaza la del padre.
        # Aquí, 'self' representa la instancia de Dog (el objeto perro) que está llamando al método.
        print("Woof! Woof!")

# DERIVED CLASS: Cat(Animal)
class Cat(Animal):
    """Clase derivada. Sobreescribe make_sound con el sonido específico del gato."""
    def make_sound(self):
        # 'self' representa la instancia de Cat.
        print("Meow! Meow!")

# DERIVED CLASS: Cow(Animal)
class Cow(Animal):
    """Clase derivada. Sobreescribe make_sound con el sonido específico de la vaca."""
    def make_sound(self):
        # 'self' representa la instancia de Cow.
        print("Moo! Moo!")
        
# DERIVED CLASS: Duck(Animal) - (Asumiendo que también existe esta clase)
class Duck(Animal):
    """Clase derivada. Sobreescribe make_sound con el sonido específico del pato."""
    def make_sound(self):
        # 'self' representa la instancia de Duck.
        print("Quack! Quack!")



class AnimalSoundSimulator:
    """
    Clase principal que gestiona la colección de animales y sus interacciones.
    """
    # Constructor: Inicializa la lista de animales del simulador.
    def __init__(self):
        # 'self' es la instancia del Simulador (el objeto que representa el sistema).
        # self.animals es un atributo que guarda la lista de objetos de animales.
        self.animals = [] 

    # Método para añadir un animal al simulador.
    def add_animal(self, animal):
        """
        Añade un objeto Animal (o cualquier subclase: Dog, Cat, etc.) a la lista.
        
        Args:
            animal: La instancia de la clase Animal o derivada que se desea añadir.
        """
        # isinstance(obj, Class): Verifica si el objeto pertenece a la clase Animal o a alguna de sus hijas.
        if isinstance(animal, Animal):
            # 'self' es la instancia del Simulador. Se añade el objeto a la lista interna.
            self.animals.append(animal)
            
            # animal.__class__.__name__ recupera el nombre de la clase del objeto (ej: "Dog").
            print(f"✅ {animal.__class__.__name__} added to the simulator")
        else:
            print("❌ Invalid animal type")

    # Método para que todos los animales hagan su sonido.
    def make_all_sounds(self):
        """
        Itera sobre la lista y llama al método make_sound() de cada objeto.
        Aquí se demuestra el POLIMORFISMO.
        """
        # 'self' es la instancia del Simulador.
        if not self.animals:
            print("No animals in the simulator")
            return

        print("\n--- Animal Sounds ---")
        for animal in self.animals:
            # POLIMORFISMO: El código NO necesita saber si 'animal' es un Dog o un Cat.
            # Simplemente llama a 'animal.make_sound()', y Python ejecuta la versión
            # correcta (la que pertenece a la CLASE real del objeto).
            animal.make_sound()


# Main Program: Creación de la instancia del simulador
simulator = AnimalSoundSimulator()
# En este punto, 'simulator' es el objeto que contiene la lista vacía de animales.

def main_menu(sim):
    """Gestiona la interacción del usuario con el simulador."""
    while True:
        print("\n--- Animal Sound Simulator ---")
        print("1. Add Dog")
        print("2. Add Cat")
        print("3. Add Cow")
        print("4. Add Duck")
        print("5. Make All Sounds")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            # Llama al método add_animal del objeto 'simulator' (sim)
            sim.add_animal(Dog())
        elif choice == '2':
            sim.add_animal(Cat())
        elif choice == '3':
            sim.add_animal(Cow())
        elif choice == '4':
            # Crea una instancia de Duck y la añade (asumiendo que Duck está definida)
            sim.add_animal(Duck()) 
        elif choice == '5':
            # Llama al método make_all_sounds del objeto 'simulator' (sim)
            sim.make_all_sounds()
        elif choice == '6':
            print("Exiting the simulator. Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu(simulator)
