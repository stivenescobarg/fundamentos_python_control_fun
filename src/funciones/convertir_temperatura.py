# convertir_temperatura.py
# Ejemplo práctico completo: conversión de temperaturas con validaciones y returns

def convertir_temperatura(valor, origen, destino):
    """
    Convierte una temperatura entre diferentes unidades.

    Args:
        valor: El valor de la temperatura a convertir
        origen: Unidad de origen ('C', 'F' o 'K')
        destino: Unidad de destino ('C', 'F' o 'K')

    Returns:
        float: La temperatura convertida, o None si los parámetros son inválidos
    """
    # Validación — retorno anticipado si las unidades no son válidas
    unidades_validas = {'C', 'F', 'K'}
    if origen not in unidades_validas or destino not in unidades_validas:
        return None

    # Caso especial — misma unidad, no hay conversión
    if origen == destino:
        return valor

    # Paso 1: Convertir a Celsius como unidad intermedia
    if origen == 'F':
        celsius = (valor - 32) * 5/9
    elif origen == 'K':
        celsius = valor - 273.15
    else:  # origen ya es 'C'
        celsius = valor

    # Paso 2: Convertir de Celsius a la unidad destino
    if destino == 'F':
        return celsius * 9/5 + 32
    elif destino == 'K':
        return celsius + 273.15
    else:  # destino es 'C'
        return celsius

print(convertir_temperatura(25, 'C', 'F'))    # 77.0
print(convertir_temperatura(98.6, 'F', 'C'))  # 37.0
print(convertir_temperatura(0, 'C', 'K'))     # 273.15
print(convertir_temperatura(20, 'X', 'Y'))    # None — unidades inválidas