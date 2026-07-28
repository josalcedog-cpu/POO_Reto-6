'''
Realice una función que permita validar si una palabra es un palíndromo.
Condición: No se vale hacer slicing para invertir la palabra y verificar que sea igual a la original.
ej:
Ana 
Radar
Anilina

-Soliución:
Para este ejercicioel programa se ejecuta con la siguiente secuencia: 
El usuario introduce una palabra que se almacena en una variable, posteriomente en una funciópn usando 
dos punteros para poder comparar letra por letra utilizando una estructura While, que junto con una 
estructura if comparando letra a letra por posición devolvera booleano que determinara si la palabra es o no es un palindromo,
volviendo finalmente un estado al programa principal que dependiendo de que estado tenga arrojara un mensaje
en consola para que el usuario sepa si su palabra es o no un palindromo.

'''

def es_pali(word):
    l = 0
    r = len(word) - 1
    while l < r: 
        if word[l] != word[r]: 
            return False
        l += 1
        r -= 1
    return True


def main(): 
    while True:
        try:
            word = str(input("Introduzca la una palabra para determinar si es un palindromo:\n"))
            if not word.strip().isalpha():
                raise ValueError("La entrada debe contener únicamente letras, sin números ni símbolos.")
            
            pali = es_pali(word.strip().lower())
            estado = "Si" if pali else "No"
            print(f"la palabra {word}, {estado} es un palindromo.")
        except ValueError as e:
            print(f"Error: {e}")
            continue
            
        cont = input("Desea ingresar otra palabra?\n")
        if cont.lower().strip() != "si": 
            break
if __name__ == "__main__":
    main()