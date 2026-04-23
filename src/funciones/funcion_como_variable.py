# funcion_como_variable.py
# Ejemplo: Las funciones son "ciudadanos de primera clase" en Python
# Pueden asignarse a variables y usarse como cualquier otro valor

def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# Asignamos la función a una variable (sin paréntesis = referencia a la función)
convertir = celsius_a_fahrenheit

# Ahora 'convertir' y 'celsius_a_fahrenheit' apuntan a la misma función
temperatura_f = convertir(25)  # Equivalente a celsius_a_fahrenheit(25)
print(f"25°C equivalen a {temperatura_f}°F")  # Imprime: 25°C equivalen a 77.0°F