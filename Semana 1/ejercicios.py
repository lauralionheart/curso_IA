#funcion factorial de un numero

def factorial (n):
    resultado = 1

    for i in range(1, n + 1):
        resultado *= i 
    return resultado    
    
       

def print_factorial(n):
    resultado = factorial(n)
    print(f"El factorial de {n} es {resultado} ")

print_factorial(5)    


def par_impar (n):
    if n % 2 == 0:
        print(f"El numero {n} es par")
    else:
        print(f"El numero {n} es impar")    

par_impar(4)        