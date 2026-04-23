# return_multiples.py
# Ejemplo: Retornar múltiples valores desde una función

def estadisticas(numeros):
    total = sum(numeros)
    promedio = total / len(numeros)
    minimo = min(numeros)
    maximo = max(numeros)
    return total, promedio, minimo, maximo  # Python los empaqueta en una tupla

datos = [4, 8, 15, 16, 23, 42]

# Desempaquetamos los valores en variables individuales
suma, media, menor, mayor = estadisticas(datos)

print(f"Suma: {suma}")        # Suma: 108
print(f"Promedio: {media}")   # Promedio: 18.0
print(f"Mínimo: {menor}")     # Mínimo: 4
print(f"Máximo: {mayor}")     # Máximo: 42