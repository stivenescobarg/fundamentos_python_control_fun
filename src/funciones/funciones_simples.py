# funciones_simples.py
# Ejemplo: Funciones simples de una sola tarea — buena práctica

# Función que verifica si un número es par
# Cada función realiza una única tarea específica
def es_par(numero):
    return numero % 2 == 0

# Función que convierte temperatura de Celsius a Fahrenheit
def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# Uso de las funciones
print(es_par(4))              # True
print(es_par(7))              # False
print(celsius_a_fahrenheit(25))  # 77.0