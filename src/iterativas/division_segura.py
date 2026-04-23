# division_segura.py
# Ejemplo: Saltar divisiones por cero con continue

numeros = [1, 2, 0, 4, 0, 6, 7]

for num in numeros:
    if num == 0:
        print("Omitiendo división por cero")
        continue  # Saltamos este elemento para evitar el error

    resultado = 10 / num
    print(f"10 / {num} = {resultado}")