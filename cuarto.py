'''
Escribir una función que reciba una lista de números enteros
y retorne la mayor suma entre dos elementos consecutivos.

-Solución: 
Para este ejercicio el programa recibe una lista de numeros enteros, de los cuales usando una función 
y una estructura for que tomando un pivote compara el valor de la suma de los primeros numeros y va comparando
las sumas de toda la lista hasta que por medio de un "if" encuentra el mayor valor posible para 2 valores consecutivos
y lo envia de vuelta a la funcion principal, que finalmente se mostrara en un mensaje de terminal.
'''

def sum(lista): 
    if len(lista) < 2:
        raise ValueError("La lista debe tener al menos dos elementos.")
    suma = 0
    great_sum = lista[0] + lista[1]
    for i in range(1, len(lista) - 1):
        suma = lista[0 + i] + lista[1 + i]
        if suma > great_sum:
            great_sum = suma
    return great_sum

        
def main(): 
    lista = []
    while True: 
        try: 
            a = int(input("Ingrese un numero entero para la lista:\n"))
            lista.append(a)
        except ValueError as e : 
            print(f"Digite solo numeros enteros: {e}")
            continue
        cont = input("¿Desea agregar otro valor a la lista?\n")
        if cont.lower() == "no": 
            break
        
    try:
        print(f"La suma consecutiva mas grande de la lista que usted ingreso es {sum(lista)}")
    except ValueError as e:
        print(f"Error: {e}")

    



if __name__ == "__main__": 
    main()
