# crear_usuario.py
# Ejemplo: Argumentos por nombre para mejorar la legibilidad del código

def crear_usuario(nombre, apellido, edad, email, activo=True):
    return {
        "nombre_completo": f"{nombre} {apellido}",
        "edad": edad,
        "email": email,
        "activo": activo
    }

# Con argumentos por nombre, el código se lee casi como prosa
# No hay que recordar el orden exacto de los parámetros
usuario = crear_usuario(
    nombre="Juan",
    apellido="Pérez",
    edad=28,
    email="juan@ejemplo.com",
    activo=False
)

print(usuario)