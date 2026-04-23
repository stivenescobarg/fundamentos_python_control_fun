# factorial_while.py
# Ejemplo: Calcular el factorial de un número con while

def calcular_factorial(n):
    resultado = 1
    while n > 0:
        resultado *= n  # Multiplicamos resultado por n en cada vuelta
        n -= 1          # Decrementamos n hasta llegar a 0
    return resultado

numero = 5
print(f"El factorial de {numero} es {calcular_factorial(numero)}")  # 120