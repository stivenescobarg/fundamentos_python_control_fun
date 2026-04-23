# Programa que valida una contraseña

# Solicita la contraseña al usuario
contrasena = input("Introduce la contraseña: ")

# Verifica si la contraseña es correcta
if contrasena == "secreta123":
    print("Acceso concedido.")
else:
    print("Contraseña incorrecta. Acceso denegado.")