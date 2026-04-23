# args_variables.py
# Ejemplo: *args — argumentos posicionales en cantidad variable

# El * convierte todos los argumentos extras en una tupla llamada 'numeros'
def sumar(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total

# Podemos pasar cualquier cantidad de argumentos
print(sumar(1, 2))           # 3
print(sumar(1, 2, 3, 4, 5))  # 15
print(sumar())               # 0 — sin argumentos también funciona