sentence = input("Introduce una frase:\n")

palabras = sentence.split()
print(type(palabras))
conteo = {}

for word in palabras:
    word = word.lower()
    if word in conteo:
        conteo[word]+=1
    else:
        conteo[word] = 1 

print(conteo)           