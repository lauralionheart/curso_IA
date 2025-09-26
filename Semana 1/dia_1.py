#menu calculadora

def suma(a,b):
    return a + b

def resta(a,b):
    return a - b

def multiplicar(a,b):
    return a * b

def dividir(a,b):
    if b == 0:
        print("No puede ser divisible por 0")
    
    return a / b





while True:

    print("Calculadora\n")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    eleccion = int(input("Introduce tu elección:\n"))
    if eleccion == 1:
        a = int(input("Introduce el primer numero para la suma:\n"))
        b = int(input("Introduce el segundo numero para la suma:\n"))
        resultado = suma(a,b)
        print(f"El resultado es {resultado}")
    elif eleccion == 2:
        a = int(input("Introduce el primer numero para la resta:\n"))
        b = int(input("Introduce el segundo numero para la resta:\n"))
        resultado = resta(a,b)
        print(f"El resultado es {resultado}")
    elif eleccion == 3:
        a = int(input("Introduce el primer numero para la multiplicación:\n"))
        b = int(input("Introduce el segundo numero para la multiplicación:\n"))
        resultado = multiplicar(a,b)
        print(f"El resultado es {resultado}")
    elif eleccion == 4:
        a = int(input("Introduce el primer numero para la división:\n"))
        b = int(input("Introduce el segundo numero para la división:\n"))
        try:
            resultado = dividir(a,b)
            print(f"El resultado es {resultado}")
        except: 
            print("Inténtalo de nuevo")    
    elif eleccion == 5:
        break
