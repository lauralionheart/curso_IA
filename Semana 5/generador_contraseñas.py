import random,string

#Paso 1 definir la funcion

def generador_contraseñas(length=12):
    if length < 4:
        raise ValueError("La contraseña tiene que tener 4 caracteres como minimo")
    mayusculas = string.ascii_uppercase
    minusculas = string.ascii_lowercase
    digitos = string.digits
    special_chars = string.punctuation

    todo = mayusculas + minusculas + digitos + special_chars
    password = [random.choice(mayusculas),
                random.choice(minusculas),
                random.choice(digitos),
                random.choice(special_chars)]
    
    #llenar los caracteres restantes
    if length > 4:
        password += random.choices(todo, k=length - 4)

    random.shuffle(password)
    return "".join(password)


#interaccion usuario

try:
    length = int(input("Introduce la longitud deseada para la contraseña (minimo 4 caracteres)"))
    contraseña = generador_contraseñas(length)
    print("Esta es la contraseña generada: ", contraseña)
except ValueError as e:
    print(e)    

