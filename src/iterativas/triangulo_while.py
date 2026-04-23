# triangulo_while.py
# Ejemplo: Generar un triángulo de asteriscos con while

def imprimir_triangulo(altura):
    fila = 1
    while fila <= altura:
        print("*" * fila)  # Imprime tantos * como indica la fila
        fila += 1

imprimir_triangulo(5)

# Resultado esperado:
# *
# **
# ***
# ****
# *****