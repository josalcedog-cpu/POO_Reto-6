# Reto 6 - Excepciones aplicadas al Reto 1

Este directorio contiene la solución a los 5 ejercicios propuestos originalmente en el Reto 1 de la clase, pero incorporando un manejo robusto de errores y validación de datos de entrada mediante el uso de excepciones (`try-except` y `raise ValueError`).

## Ejercicios y Soluciones

### 1. Calculadora Básica (`primero.py`)
Implementa una función que realiza operaciones matemáticas básicas (`+`, `-`, `*`, `/`) entre dos números recibidos por consola.
*   **Solución:** Se utiliza una estructura `match-case` junto con funciones `lambda` para identificar y ejecutar las operaciones correspondientes. 
*   **Manejo de Excepciones:** Se incorporó control para evitar cierres inesperados por `ValueError` (cuando no se digitan números válidos), `ZeroDivisionError` (división por cero), y se levanta explícitamente un `ValueError` si el operador no es válido.

### 2. Validador de Palíndromos (`segundo.py`)
Programa que determina si una palabra es un palíndromo sin hacer uso del *slicing* de Python.
*   **Solución:** Se implementó la lógica de dos punteros (uno posicionado al inicio y otro al final de la palabra). Ambos avanzan hacia el centro comparando letra por letra.
*   **Manejo de Excepciones:** Se restringe la entrada a exclusivamente caracteres alfabéticos. Si el usuario ingresa números, símbolos o cadenas vacías, se genera y atrapa un `ValueError`.

### 3. Filtro de Números Primos (`tercero.py`)
Recibe una lista de números enteros ingresada por el usuario y retorna únicamente aquellos que son números primos.
*   **Solución:** La validación consiste en iterar los posibles divisores desde 2 hasta la raíz cuadrada del número. Si el residuo (módulo) da cero, no es primo.
*   **Manejo de Excepciones:** El ingreso de datos está blindado con `try-except` para evitar cadenas de texto donde se esperan enteros, e incorpora un `raise ValueError` específico para impedir el ingreso de números menores a 1.

### 4. Mayor Suma Consecutiva (`cuarto.py`)
Evalúa una lista de números enteros y devuelve el valor de la mayor suma posible entre dos elementos que estén adyacentes.
*   **Solución:** Un bucle `for` recorre las posiciones y suma pares consecutivos, comparando en cada ciclo si la suma actual supera al registro máximo anterior (pivote).
*   **Manejo de Excepciones:** Se valida con un `raise ValueError` que el arreglo proveído tenga de manera obligatoria dos o más números. De no ser así, el programa captura la excepción antes de que falle con un `IndexError`.

### 5. Identificador de Anagramas (`quinto.py`)
Toma una lista de cadenas de texto y retorna aquellas palabras que sean anagramas (es decir, que tengan la misma cantidad de caracteres y frecuencias).
*   **Solución:** Cada palabra es ordenada alfabéticamente y transformada en una `tupla`. Estas tuplas operan como llaves de un diccionario que lleva la cuenta de coincidencias; si alguna llave se repite más de una vez, la palabra original es un anagrama.
*   **Manejo de Excepciones:** La estructura cuenta con un bloque `try-except` que emite un `ValueError` en caso de que las palabras ingresadas por el usuario sean espacios en blanco o contengan caracteres alfanuméricos incompatibles.
