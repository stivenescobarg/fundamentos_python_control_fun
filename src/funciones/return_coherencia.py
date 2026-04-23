# return_coherencia.py
# Buena práctica: una función siempre debe devolver el mismo tipo de dato

# ENFOQUE MEJORADO: siempre devuelve una lista (vacía si hay error)
# Así el código que llama a la función no necesita verificar el tipo
def filtrar_positivos(numeros):
    if not isinstance(numeros, list):
        return []  # Lista vacía en caso de argumento inválido (no None, no False)

    return [num for num in numeros if num > 0]

# Siempre obtenemos una lista — podemos iterar sin verificar el tipo
print(filtrar_positivos([1, -2, 3, -4, 5]))  # [1, 3, 5]
print(filtrar_positivos("no es lista"))       # []
print(filtrar_positivos([]))                  # []