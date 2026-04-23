# bucles_anidados_break.py
# Ejemplo: break en bucles anidados — solo afecta al bucle más interno
# Para salir de múltiples niveles se usa una variable bandera

# Parte 1: break + continue solo afectan al bucle interno
for i in range(1, 4):
    print(f"Grupo {i}:")

    for j in range(1, 6):
        if j == 3:
            print("  Saltando el elemento 3")
            continue  # Solo salta en el bucle interno

        print(f"  Elemento {j}")

    print("Fin del grupo\n")

# Parte 2: Salir de múltiples bucles usando una variable bandera
print("--- Búsqueda con bandera ---")
encontrado = False

for i in range(5):
    for j in range(5):
        if i * j > 10:
            print(f"Valor encontrado: {i} * {j} = {i * j}")
            encontrado = True
            break  # Sale del bucle interno

    if encontrado:
        break  # Sale del bucle externo gracias a la bandera