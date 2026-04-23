# return_calificacion.py
# Ejemplo: Returns tempranos para evitar if/elif/else anidados

def obtener_calificacion(puntuacion):
    # Return temprano para casos inválidos
    if puntuacion < 0 or puntuacion > 100:
        return "Puntuación inválida"

    # Cada return sale de la función — no se necesitan elif
    if puntuacion >= 90:
        return "Sobresaliente"
    if puntuacion >= 70:
        return "Notable"
    if puntuacion >= 60:
        return "Bien"
    if puntuacion >= 50:
        return "Suficiente"

    return "Insuficiente"  # Solo llega aquí si puntuacion < 50

# Probamos diferentes puntuaciones
print(obtener_calificacion(95))   # Sobresaliente
print(obtener_calificacion(75))   # Notable
print(obtener_calificacion(40))   # Insuficiente
print(obtener_calificacion(-5))   # Puntuación inválida