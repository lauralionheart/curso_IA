def reverse_string(string):
    invertida = ""
    for i in string:
        invertida = i + invertida
    return invertida   
        


def conteo_vocales(string):
    contador = 0
    for letra in string:
        if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
            contador += 1
    return contador






def palindromo(string):
    normalizada = string.lower().replace(" ","")
    

    if normalizada == normalizada[::-1]:
        print("Es palindromo")
    else:
        print("No lo es")    

    


