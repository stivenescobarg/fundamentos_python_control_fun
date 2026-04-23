# return_none.py
# Ejemplo: Funciones sin return explícito devuelven None automáticamente

def saludar(nombre):
    print(f"Hola, {nombre}")
    # Sin return explícito → Python retorna None

# La función muestra un mensaje pero no devuelve un valor utilizable
resultado = saludar("Laura")
print(f"La función devolvió: {resultado}")  # La función devolvió: None

# Esto es correcto para funciones que realizan ACCIONES (imprimir, guardar)
# pero no necesitan producir un resultado