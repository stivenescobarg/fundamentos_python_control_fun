# return_anticipado.py
# Ejemplo: Return anticipado para manejar casos especiales sin anidar if/else

def dividir_seguro(a, b):
    # Verificación de seguridad — salida anticipada antes del cálculo
    if b == 0:
        print("Error: División por cero")
        return None  # Termina la función aquí, el código de abajo no se ejecuta

    # Este código solo llega a ejecutarse si b no es cero
    resultado = a / b
    return resultado

print(dividir_seguro(10, 2))   # 5.0
print(dividir_seguro(10, 0))   # Error: División por cero → None