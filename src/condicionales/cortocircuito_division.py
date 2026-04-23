# Programa que evita división por cero usando cortocircuito

# Variables de la división
dividendo = 10
divisor = 0

# Verifica primero que el divisor no sea cero
if divisor != 0 and dividendo / divisor > 1:
    print("El resultado de la división es mayor que 1.")
else:
    print("No es posible dividir entre cero.")