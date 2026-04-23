# control_saldo.py
# Ejemplo: Bucle while con condición de salida variable, break y continue

saldo = 1000

while saldo > 0:
    print(f"Saldo actual: {saldo}€")
    gasto = float(input("Introduce la cantidad a gastar (0 para salir): "))

    if gasto == 0:
        break  # Salimos del bucle inmediatamente si el usuario escribe 0

    if gasto > saldo:
        print("No tienes suficiente saldo.")
        continue  # Volvemos al inicio sin descontar nada

    saldo -= gasto

print(f"Saldo final: {saldo}€")