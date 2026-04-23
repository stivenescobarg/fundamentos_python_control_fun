# calcular_area.py
# Ejemplo: Función que recibe parámetros, realiza un cálculo y retorna el resultado

def calcular_area_rectangulo(base, altura):
    area = base * altura
    return area  # Devolvemos el resultado con return

# Llamamos a la función y guardamos el resultado en una variable
resultado = calcular_area_rectangulo(5, 3)
print(f"El área del rectángulo es: {resultado}")  # Imprime: 15