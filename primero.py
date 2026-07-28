''' Crear una función que realice operaciones básicas (suma, resta, multiplicación, división)
entre dos números, según la elección del usuario, la forma de entrada de la función será
los dos operandos y el caracter usado para la operación."

- Solución: 
Para la solución de este ejercicio dividí el programa en 2 funciones:
una que ejecuta las operaciones aritméticas y otra (main) que recibe los datos del usuario
y muestra el resultado. La secuencia lógica es: el programa recibe 2 valores de punto flotante (a, b)
y un operador. La función op recibe estas variables y, mediante una estructura match-case, identifica
la operación solicitada. Se utiliza el método strip() para eliminar posibles espacios en blanco del
operador ingresado.
Cada caso define una función lambda que ejecuta la operación correspondiente, y finalmente la función
retorna el resultado. El programa está envuelto en una estructura try-except para capturar errores
de entrada inválida (ValueError) o división entre cero (ZeroDivisionError), evitando que el programa
se detenga.
'''
def op(a,b,operacion): 
  
  match operacion.strip(): 
    case "+":
     res = lambda x , y : x + y
    case "-":
     res = lambda x , y : x - y 
    case "*": 
     res = lambda x , y : x * y
    case "/":
     res = lambda x , y : x / y
    case _:
     raise ValueError(f"Operador no válido: {operacion}")
  return res(a,b)

def main():
  while True: 
    try:  
      print("Ingrese los valores de los operandos a y b.")
      a = float(input("a = "))
      b = float(input("b = "))
      operacion= str(input("Ahora indique una operación ( + , - , * , / )\n"))
      result = op(a,b, operacion)
      print(f"El resultado de su operación de {a} y {b} es: {result}")
    except ValueError as e:
      print(f"Error: {e}")
    except ZeroDivisionError as e: 
      print (f"Error: {e}")
    c = input("¿Desea realizar otra operacion?\n").strip().lower()
    if c == "no": 
      break



if __name__ == "__main__":
  main()


