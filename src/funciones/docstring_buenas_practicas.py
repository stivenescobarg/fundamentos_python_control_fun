# docstring_buenas_practicas.py
# Ejemplo: Buenas prácticas al escribir docstrings

import random
import string

# BP1: Usar verbos en presente — describe qué HACE la función
def generar_contrasena(longitud=8):
    """
    Genera una contraseña aleatoria.

    Args:
        longitud: Número de caracteres de la contraseña (predeterminado: 8)

    Returns:
        Una cadena con la contraseña generada
    """
    caracteres = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(caracteres) for _ in range(longitud))

# BP2: Especificar el tipo de dato esperado y retornado
def contar_palabras(texto):
    """
    Cuenta el número de palabras en un texto.

    Args:
        texto (str): El texto a analizar

    Returns:
        int: El número de palabras encontradas
    """
    return len(texto.split())

# BP3: Incluir ejemplos prácticos en el docstring
def formatear_nombre(nombre, apellido):
    """
    Formatea un nombre completo en formato "Apellido, Nombre".

    Args:
        nombre: Nombre de la persona
        apellido: Apellido de la persona

    Returns:
        Cadena formateada como "Apellido, Nombre"

    Ejemplo:
        >>> formatear_nombre("Juan", "Pérez")
        'Pérez, Juan'
    """
    return f"{apellido}, {nombre}"

# BP4: Documentar excepciones posibles
def obtener_elemento(lista, indice):
    """
    Obtiene un elemento de una lista por su índice.

    Args:
        lista: La lista de elementos
        indice: Posición del elemento a obtener (comienza en 0)

    Returns:
        El elemento en la posición especificada

    Raises:
        IndexError: Si el índice está fuera del rango de la lista
    """
    return lista[indice]

# Uso de las funciones
print(generar_contrasena(12))
print(contar_palabras("Python es un lenguaje versátil"))  # 5
print(formatear_nombre("Juan", "Pérez"))                  # Pérez, Juan
print(obtener_elemento([10, 20, 30], 1))                  # 20