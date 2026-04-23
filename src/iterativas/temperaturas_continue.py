# temperaturas_continue.py
# Ejemplo: Filtrar temperaturas negativas con continue

temperaturas = [22, -5, 28, 31, -15, 19, 26, -8]

print("Temperaturas positivas:")
for temp in temperaturas:
    if temp <= 0:
        continue  # Ignoramos temperaturas negativas o cero

    print(f"{temp}°C")