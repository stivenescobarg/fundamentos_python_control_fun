# numeros_primos.py
# Ejemplo: Encontrar números primos en un rango usando for y break

def es_primo(num):
    # Los números menores a 2 no son primos
    if num < 2:
        return False
    # Solo necesitamos verificar hasta la raíz cuadrada del número
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False  # Si es divisible, no es primo → salimos
    return True

# Recolectar todos los primos entre 2 y 19
primos = []
for num in range(2, 20):
    if es_primo(num):
        primos.append(num)

print(f"Números primos entre 2 y 19: {primos}")  # [2, 3, 5, 7, 11, 13, 17, 19]