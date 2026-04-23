# continue_ejemplo.py
# Ejemplo: La sentencia continue — salta la iteración actual

for numero in range(1, 11):
    if numero % 2 == 0:  # Si el número es par...
        continue          # ...saltamos al siguiente, sin ejecutar el print

    print(f"Número impar: {numero}")

# Resultado esperado:
# Número impar: 1
# Número impar: 3
# Número impar: 5
# Número impar: 7
# Número impar: 9