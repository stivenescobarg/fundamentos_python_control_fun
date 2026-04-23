# docstring_simple.py
# Ejemplo: Comparación entre docstring mínimo y docstring completo para la misma función

# Versión mínima — una sola línea es suficiente para funciones muy simples
def es_mayor_de_edad_v1(edad):
    """Determina si una persona es mayor de edad (18 años o más)."""
    return edad >= 18

# Versión completa — más detallada, útil cuando hay matices que aclarar
def es_mayor_de_edad_v2(edad):
    """
    Determina si una persona es mayor de edad.

    Args:
        edad: Edad de la persona en años

    Returns:
        True si la edad es 18 o mayor, False en caso contrario
    """
    return edad >= 18

print(es_mayor_de_edad_v1(20))  # True
print(es_mayor_de_edad_v2(15))  # False