# diccionarios_for.py
# Ejemplo: Iterar sobre diccionarios de diferentes formas

usuario = {"nombre": "Laura", "edad": 28, "ciudad": "Madrid"}

# Por defecto, al iterar un diccionario se recorren sus claves
print("--- Iterando sobre claves ---")
for clave in usuario:
    print(f"Clave: {clave}, Valor: {usuario[clave]}")

# items() devuelve pares clave-valor
print("\n--- Usando items() ---")
for clave, valor in usuario.items():
    print(f"{clave}: {valor}")

# values() devuelve solo los valores
print("\n--- Usando values() ---")
for valor in usuario.values():
    print(valor)