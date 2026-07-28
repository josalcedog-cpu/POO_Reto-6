'''
Escribir una función que reciba una lista de números y devuelva solo aquellos que son primos.
La función debe recibir una lista de enteros y retornar solo aquellos que sean primos.

-Solución: 
El programa consiste en dos listas vacias de numeros naturales que va a almacenar todos los numeros
que el usuario indique y una lista de numeros primos donde se va a almacenar los numeros primos de la lista previa
el sistema primero recibe una lista de numeros naturales, y posteriormente con una estructura for recorre todos
los valores de la lista uno a uno, compara si es menor que dos ya que cero y uno no son primos, y a continuación
usando otra estructura for y una función range crea un rango de numeros que pueden ser divisibles entre el valor
que se este comparando; se usa la raiz del numero mas uno ya que si estos numeros no son dividendos no lo seran
para el resto del numeros de 2 a n  y se suma 1 ya que la función range toma desde uno menos que la posicion indicada.
finalmente una estructura if que compara con el modulo del valor de la lista, siendo que sea igual a cero entonces el
número no es primo, en caso de que sea distinto de cero se agregará en la lista de numeros primos que se mostrará
al final del programa.

'''




def main():
    lista_num = []
    lista_primos = []
    while True: 
        try: 
            a = int(input("Ingrese valores para determinar cuales son números primos: "))
            if a < 1: 
                raise ValueError("Digite solo números positivos.")

        except ValueError as e: 
            print(f"ERROR: {e}")
            continue
        lista_num.append(a)
        cont = input("¿Desea agregar otro número?\n")
        if cont.lower() == "no":
            break
    for i in lista_num:
        if i < 2: 
            continue
        for n in range (2, int(i**0.5)+1):
            if i % n == 0: 
                break
        else: 
            lista_primos.append(i)
    print (f"Los numeros primos de su lista son estos: {lista_primos}")
    print(f"La lista que usted introdujo: {lista_num}")


if __name__ == "__main__": 
    main()