# condicional_anidado_usuario.py

# Programa que valida usuario y contraseña

# Variables
usuario = "admin"
contrasena = "1234"

# Verifica el usuario
if usuario == "admin":

    # Verifica la contraseña
    if contrasena == "1234":
        print("Acceso concedido.")

    else:
        print("Contraseña incorrecta.")

else:
    print("Usuario no reconocido.")