# break_ejemplo.py
# Ejemplo: La sentencia break — detiene el bucle de inmediato

for numero in range(1, 11):
    if numero == 5:
        print("¡Encontrado el 5! Saliendo del bucle...")
        break  # Termina el bucle aquí, sin seguir con el 6 al 10
    print(f"Número actual: {numero}")

print("Bucle terminado")

# Resultado esperado:
# Número actual: 1
# Número actual: 2
# Número actual: 3
# Número actual: 4
# ¡Encontrado el 5! Saliendo del bucle...
# Bucle terminado