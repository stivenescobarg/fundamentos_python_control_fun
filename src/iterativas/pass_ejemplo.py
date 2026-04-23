# pass_ejemplo.py
# Ejemplo: La sentencia pass como marcador de "no hacer nada"

# pass no ejecuta ninguna operación, pero satisface la sintaxis de Python
for numero in range(1, 10):
    if numero % 2 == 0:
        pass  # Explícitamente no hacemos nada con los pares
    else:
        print(f"Procesando número impar: {numero}")

# pass también sirve para funciones aún no implementadas
def procesar_datos():
    pass  # TODO: implementar esta función

procesar_datos()  # El programa no lanza error aunque la función esté vacía