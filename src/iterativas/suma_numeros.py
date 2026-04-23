# suma_numeros.py
# Ejemplo: Calcular la suma de los primeros n números con for

n = 10
suma = 0

for i in range(1, n + 1):
    suma += i  # Acumulamos cada número en la variable suma

print(f"La suma de los primeros {n} números es: {suma}")  # 55