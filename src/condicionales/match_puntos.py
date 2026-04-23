# match_puntos.py

# Programa que identifica la posición de un punto

# Variable con las coordenadas
punto = (0, 0)

# Evaluación del punto
match punto:

    case (0, 0):
        print("El punto está en el origen.")

    case (0, y):
        print(f"El punto está en el eje Y en y={y}.")

    case (x, 0):
        print(f"El punto está en el eje X en x={x}.")

    case (x, y):
        print(f"El punto está en coordenadas x={x}, y={y}.")