# suma_datos_validos.py
# Ejemplo: Saltar datos inválidos con continue al procesar una lista mixta

datos = ["25", "error", "42", "texto", "17"]

suma = 0
for valor in datos:
    if not valor.isdigit():
        print(f"Valor no numérico ignorado: '{valor}'")
        continue  # Saltamos los valores que no son números

    suma += int(valor)

print(f"La suma de los valores válidos es: {suma}")