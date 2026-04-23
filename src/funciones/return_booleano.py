# return_booleano.py
# Ejemplo: Funciones predicado — devuelven True o False para expresar condiciones

def es_mayor_de_edad(edad):
    return edad >= 18  # La expresión ya es booleana, no necesita if/else

def es_correo_valido(email):
    return "@" in email and "." in email  # Combina condiciones en una sola línea

# Las funciones predicado se leen de forma natural en condicionales
usuario_edad = 16
if es_mayor_de_edad(usuario_edad):
    print("Acceso permitido")
else:
    print("Acceso denegado")  # Imprime: Acceso denegado

# Verificar un correo
print(es_correo_valido("usuario@ejemplo.com"))  # True
print(es_correo_valido("usuarioejemplo.com"))   # False