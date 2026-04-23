# while_true.py
# Ejemplo: Bucle infinito controlado con while True y break

# while True crea un bucle que no tiene condición de salida natural
# Por eso usamos break de forma explícita para salir
while True:
    respuesta = input("¿Quieres continuar? (s/n): ").lower()

    if respuesta == "n":
        print("Programa finalizado.")
        break  # Única salida del bucle

    if respuesta == "s":
        print("Continuando...")
    else:
        print("Respuesta no válida. Introduce 's' o 'n'.")