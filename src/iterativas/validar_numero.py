# validar_numero.py
# Ejemplo: Usar while para solicitar entrada válida al usuario

# El bucle continúa hasta que el usuario ingrese un número
entrada = ""
while not entrada.isdigit():
    entrada = input("Introduce un número: ")

print(f"Has introducido el número: {entrada}")