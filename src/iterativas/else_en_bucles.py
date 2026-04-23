# else_en_bucles.py
# Ejemplo: Cláusula else en bucles — se ejecuta si NO hubo break

# Caso 1: No se encuentra primo → el else SÍ se ejecuta
numeros_sin_primo = [4, 6, 8, 9, 10, 12]

for num in numeros_sin_primo:
    if num % 2 != 0 and num % 3 != 0:
        print(f"¡Encontrado un primo: {num}!")
        break
else:
    # Se ejecuta porque el bucle terminó sin break
    print("No se encontró ningún número primo en la lista")

print()

# Caso 2: Se encuentra primo → el else NO se ejecuta
numeros_con_primo = [4, 6, 7, 8, 10]

for num in numeros_con_primo:
    if num % 2 != 0 and num % 3 != 0:
        print(f"¡Encontrado un primo: {num}!")
        break
else:
    # NO se ejecuta porque el bucle terminó con break
    print("No se encontró ningún número primo en la lista")