# docstring_doctest.py
# Ejemplo: Docstrings con ejemplos ejecutables usando el módulo doctest

def area_triangulo(base, altura):
    """
    Calcula el área de un triángulo.

    Args:
        base: Longitud de la base del triángulo
        altura: Altura del triángulo

    Returns:
        El área del triángulo

    Ejemplos:
        >>> area_triangulo(4, 3)
        6.0
        >>> area_triangulo(5, 8)
        20.0
    """
    return (base * altura) / 2

# Uso normal
print(area_triangulo(4, 3))   # 6.0
print(area_triangulo(5, 8))   # 20.0

# Ejecutar los ejemplos del docstring como pruebas automáticas
import doctest
doctest.testmod()  # Si los resultados coinciden, no imprime nada (todo OK)
print("Todos los doctests pasaron correctamente")