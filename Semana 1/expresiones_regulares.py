import re

def clean_text(text):
    #quita la puntuacion
    text = re.sub(r"[^\w\s]","",text)
    #quita los espacios
    text= " ".join(text.split())
    #convierte a minusculas todo el texto
    return text.lower()

texto = "    Hola, mundo.!!! Bienvenido a Python, Programando....     "
texto_limpio = clean_text(texto)
print(texto_limpio)



#def es_palindromo(texto):
    #texto = "".join(char.lower() for char in texto if char.isalnum())
    #return texto == texto[::-1]

#input_text = input("Introduce un texto\n")
#if es_palindromo(input_text):
    #print(f"{input_text} es palindromo")
#else:
    #print(f"{input_text} no es palindromo")  



def is_palindrome(text):
    texto = re.sub(r"[^\w]", "", text.lower()) #quita todo lo que no sea letras, numeros y _ con la negacion ^
    texto_invertido = texto[::-1]
    
    return texto == texto_invertido


