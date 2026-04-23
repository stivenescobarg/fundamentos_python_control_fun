# match_roles.py

# Programa que clasifica usuarios según el rol

# Lista de usuarios
usuarios = [
    {"nombre": "Ana", "rol": "admin"},
    {"nombre": "Luis", "rol": "usuario"},
    {"nombre": "Marta", "rol": "moderador"}
]

# Recorre cada usuario
for usuario in usuarios:

    # Evalúa el rol
    match usuario:

        case {"rol": "admin"}:
            print(f"{usuario['nombre']} tiene permisos de administrador.")

        case {"rol": "moderador"}:
            print(f"{usuario['nombre']} puede moderar contenidos.")

        case {"rol": "usuario"}:
            print(f"{usuario['nombre']} es un usuario regular.")

        case _:
            print(f"Rol de {usuario['nombre']} desconocido.")