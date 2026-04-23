# return_como_tupla.py
# Ejemplo: Capturar múltiples valores de retorno como una tupla

def estadisticas(numeros):
    total = sum(numeros)
    promedio = total / len(numeros)
    minimo = min(numeros)
    maximo = max(numeros)
    return total, promedio, minimo, maximo

datos = [4, 8, 15, 16, 23, 42]

# También podemos capturar el resultado como una sola variable (tupla)
resultado = estadisticas(datos)

print(type(resultado))  # <class 'tuple'>
print(resultado)        # (108, 18.0, 4, 42)
print(resultado[1])     # 18.0 — accedemos al promedio por índice