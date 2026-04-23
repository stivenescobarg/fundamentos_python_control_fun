# parametros_posicionales.py
# Ejemplo: Parámetros posicionales — se asignan según el orden de los argumentos

def calcular_precio_final(precio_base, impuesto):
    return precio_base + (precio_base * impuesto)

# 100 va a precio_base, 0.21 va a impuesto (por posición)
total = calcular_precio_final(100, 0.21)
print(f"Precio final: {total}")  # Imprime: Precio final: 121.0