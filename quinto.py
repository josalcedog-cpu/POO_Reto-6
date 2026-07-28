'''
Escribir una función que reciba una lista de strings y retorne únicamente
aquellos elementos que tengan los mismos caracteres.(anagramas)
Ejemplo: entrada ["amor", "roma", "perro"] → salida ["amor", "roma"]

-Solución: 
Para este ejercicio separe el programa en dos logicas, recolectar el arreglo de palabras
y el filtrado de las mismas; el programa recibe el arreglo de plabras, posteriormente
en una estructructura for que recorre la lista palabra por palabra y la almacena en un diccionaro
conviertiendo la palabra ya ordenada en una tupla para que el diccionario pueda admitirlo y le asigna 
un valor para posteriormente determinar si hay otra palabra con la misma estructura y devuelve una lista
con el resultado de cuales palabras tienen las letras repetidas, si el valor es uno no tiene anagramas,
en caso de que si tenga se mostraran en el terminal.
'''

def tiene_anagrama(palabras): 
    count = {}

    for p in palabras: 
        order = tuple(sorted(p))
        count[order] = count.get(order, 0) + 1

    resultado = []
    for p in palabras:
        order = tuple(sorted(p))
        if count[order] > 1:
            resultado.append(p)
            
    return resultado

def main(): 
    palabras = []

    while True: 
        try:
            a = input("Ingrese una palabra para agregar a la lista:\n").strip().lower()

            if not a: 
                raise ValueError("No puede introducir un espacio en blanco o vacío, introduzca una palabra.")
                
            if not a.isalpha():
                raise ValueError("Introduzca una palabra sin valores numéricos o símbolos.")
        except ValueError as e:
            print(f"Error: {e}")
            continue
            
        palabras.append(a)
        cont = input("¿Desea agregar otra palabra?:\n").strip().lower()
        if cont == "no":
            break


    z = tiene_anagrama(palabras)
    print(f"Lista de palabras: {palabras}")
    if not z: 
        print("No se encontraron anagramas.")
    else: 
        print(f"Anagramas encontrados:\t{z}")

if __name__ == "__main__":
    main()
