#with open("sample.txt","w") as file:   #abrir un archivo, r (por defecto)-> leer, w -> escribir
     #content = file.read() # leera todo el contenido del archivo y se almacena en la variable
     #print(content)
     #file.write("Hello world!")
     #file.writelines(["Laura","Lara", "Larita"])

# el archivo se cierra automaticamente con with    


#importante manejar las cosas con try except , para evitar crasheos

#try:
     #with open("sample.txt","r") as file:
          #content = file.read()
#except FileNotFoundError:
     #print("Archivo no encontrado")           


def count_words_and_line(filename):
    try:    
        with open(filename,"r") as file:
            lines = file.readlines() #leemos todas las lineas en una lista
            line_count = len(lines) # numero de lineas
            word_count = sum(len(line.split()) for line in lines) #total de palabras
        print(lines)                     
        print(f"Número de líneas: {line_count}")
        print(f"Número de palabras: {word_count}")
        print("Contenido línea por línea:")
    except FileNotFoundError:
        print(f"El archivo {filename} no se ha encontrado!")

count_words_and_line("texto.txt")

