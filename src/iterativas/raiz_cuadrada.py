# raiz_cuadrada.py
# Ejemplo: Aproximar la raíz cuadrada con while — método de Newton

def calcular_raiz_cuadrada(numero, precision=0.0001):
    aproximacion = numero / 2  # Valor inicial de partida

    # El while continúa mientras el error sea mayor a la precisión deseada
    while abs(aproximacion**2 - numero) > precision:
        aproximacion = (aproximacion + numero / aproximacion) / 2

    return aproximacion

print(f"Raíz cuadrada de 25: {calcular_raiz_cuadrada(25):.6f}")  # 5.000000
print(f"Raíz cuadrada de 7: {calcular_raiz_cuadrada(7):.6f}")    # 2.645751