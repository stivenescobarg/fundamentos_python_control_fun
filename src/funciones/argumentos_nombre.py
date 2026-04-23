# argumentos_nombre.py
# Ejemplo: Argumentos por nombre (keyword arguments) — el orden no importa

def dividir(dividendo, divisor):
    return dividendo / divisor

# Usando argumentos posicionales (orden importa)
resultado1 = dividir(10, 2)
print(f"Posicional: {resultado1}")  # 5.0

# Usando argumentos por nombre (podemos cambiar el orden)
resultado2 = dividir(divisor=2, dividendo=10)
print(f"Por nombre: {resultado2}")   # 5.0 — mismo resultado, diferente orden