#TUPLAS: estructura de datos inmutable, una vez creada su contenido no puede ser editado, eliminado o cambiado
#las tuplas son mas rapidas que las listas 

mi_tupla = (1,2,3) 
frutas = ("manzana", "platano", "cereza")
print(frutas[0]) #se accede por indice
print(frutas[-1]) #ultimo elemento

print(mi_tupla + (4,5,)) #adicion de otra tupla



#SET un conjunto es una coleccion desordenada de elementos unicos, son mutables pero no permiten duplicados
ingredientes = {"chocolate", "azucar", "harina"}
ingredientes.add("huevos")
ingredientes.remove("azucar")
print(ingredientes)

set_a = {"pi", "pa", "pu"}
set_b = {"pa","pi"}

print(set_a | set_b) #UNION DE CONJUNTOS
print(set_a & set_b) #INTERSECCION DE LOS 2 CONJUNTOS
print(set_a - set_b) #DIFERENCIA

######################################################

#Verificador de ingredientes

#Definir la receta de ingredientes

ingredientes_receta = {"harina","azucar","mantequilla","huevos","leche"}

#Obtener la entrada del usuario 

input_usuario = input("Introduce los ingredientes que tienes (separados por comas):")
ingredientes_usuario = set(input_usuario.split(", ")) #convierte la lista en conjunto 

#comparar los ingredientes

ingredientes_faltantes = ingredientes_receta - ingredientes_usuario 
ingredientes_extra = ingredientes_usuario - ingredientes_receta

# resultados

print("\n--- Resultados del verificador de ingredientes ---")

if ingredientes_faltantes:
    print(f"Te faltan los siguientes ingredientes:{", ".join(ingredientes_faltantes)}")
else:
    print("Tienes todos los ingredientes necesarios")  

if ingredientes_extra:
    print(f"Tienes los siguientes ingredientes extra: {", ".join(ingredientes_extra)}")
else:
    print("Tienes todos los ingredientes necesarios")        


