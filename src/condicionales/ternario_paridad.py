# ternario_paridad.py

# Programa que clasifica números como pares o impares

# Lista de números
numeros = [1, 2, 3, 4, 5]

# Lista por comprensión
paridad = ["par" if n % 2 == 0 else "impar" for n in numeros]

# Muestra el resultado
print(paridad)