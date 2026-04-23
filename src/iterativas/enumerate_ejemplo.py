# enumerate_ejemplo.py
# Ejemplo: Uso de enumerate() como alternativa elegante a range(len())

nombres = ["Ana", "Carlos", "Elena"]

# enumerate() devuelve pares de (índice, valor) automáticamente
for indice, nombre in enumerate(nombres):
    print(f"Posición {indice}: {nombre}")

# Resultado esperado:
# Posición 0: Ana
# Posición 1: Carlos
# Posición 2: Elena