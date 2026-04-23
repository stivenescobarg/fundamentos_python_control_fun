# buscar_elemento.py
# Ejemplo: Búsqueda eficiente con break — se detiene al encontrar el elemento

def buscar_elemento(lista, objetivo):
    for indice, elemento in enumerate(lista):
        if elemento == objetivo:
            return indice  # Retornamos inmediatamente al encontrarlo

    return -1  # Si terminamos el bucle sin encontrarlo, retornamos -1

numeros = [4, 7, 2, 9, 1, 5]
posicion = buscar_elemento(numeros, 9)
print(f"El elemento se encuentra en la posición: {posicion}")

# Buscar un elemento que no existe
posicion2 = buscar_elemento(numeros, 99)
print(f"Posición de 99: {posicion2}")  # -1