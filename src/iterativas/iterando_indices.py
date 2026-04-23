# iterando_indices.py
# Ejemplo: Iterar con índices usando range(len())

nombres = ["Ana", "Carlos", "Elena"]

# Combinamos range() con len() para acceder al índice y al elemento
for i in range(len(nombres)):
    print(f"Posición {i}: {nombres[i]}")

# Resultado esperado:
# Posición 0: Ana
# Posición 1: Carlos
# Posición 2: Elena