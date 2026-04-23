# for_anidados.py
# Ejemplo: Bucles for anidados — tabla de multiplicación 3x3

# El bucle externo controla las filas y el interno las columnas
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} × {j} = {i*j}", end="\t")
    print()  # Salto de línea después de cada fila

# Resultado esperado:
# 1 × 1 = 1    1 × 2 = 2    1 × 3 = 3
# 2 × 1 = 2    2 × 2 = 4    2 × 3 = 6
# 3 × 1 = 3    3 × 2 = 6    3 × 3 = 9