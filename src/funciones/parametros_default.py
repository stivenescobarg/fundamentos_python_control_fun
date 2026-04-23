# parametros_default.py
# Ejemplo: Parámetros con valores predeterminados

# Si no se proporciona 'mensaje', se usará "¡Bienvenido!" por defecto
def saludar(nombre, mensaje="¡Bienvenido!"):
    print(f"Hola {nombre}. {mensaje}")

# Solo pasamos 'nombre' → usa el mensaje predeterminado
saludar("Carlos")
# Imprime: Hola Carlos. ¡Bienvenido!

# Pasamos ambos argumentos → usa el mensaje personalizado
saludar("María", "¿Cómo estás hoy?")
# Imprime: Hola María. ¿Cómo estás hoy?