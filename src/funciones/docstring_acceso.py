# docstring_acceso.py
# Ejemplo: Acceder al docstring en tiempo de ejecución

def calcular_promedio(numeros):
    """
    Calcula el promedio de una lista de números.

    Args:
        numeros: Una lista de valores numéricos

    Returns:
        El promedio como valor flotante
    """
    return sum(numeros) / len(numeros)

# Acceder al docstring directamente con el atributo __doc__
print(calcular_promedio.__doc__)

# O usar la función help() — muestra información formateada
help(calcular_promedio)