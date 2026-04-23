# parametros_orden.py
# Ejemplo: El orden importa — los parámetros con default van al final

# CORRECTO: parámetros sin default primero, con default al final
def crear_perfil(nombre, edad, ciudad="Madrid"):
    return f"Perfil: {nombre}, {edad} años, {ciudad}"

print(crear_perfil("Ana", 30))            # Perfil: Ana, 30 años, Madrid
print(crear_perfil("Luis", 25, "Bogotá")) # Perfil: Luis, 25 años, Bogotá

# INCORRECTO: causaría SyntaxError en Python
# def crear_perfil(nombre, ciudad="Madrid", edad):  # ← ERROR de sintaxis
#     return f"Perfil: {nombre}, {edad} años, {ciudad}"