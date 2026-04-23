# juego_adivinanza.py
# Ejemplo: Bucle while controlado por eventos — juego de adivinanza

import random

objetivo = random.randint(1, 10)
intentos = 0
adivinado = False

# El bucle continúa mientras no se haya adivinado Y queden intentos
while not adivinado and intentos < 3:
    intentos += 1
    numero = int(input(f"Intento {intentos}/3: Adivina un número del 1 al 10: "))

    if numero == objetivo:
        print(f"¡Correcto! Has adivinado en {intentos} intentos.")
        adivinado = True
    else:
        pista = "mayor" if numero < objetivo else "menor"
        print(f"Incorrecto. El número es {pista} que {numero}.")

if not adivinado:
    print(f"Se acabaron los intentos. El número era {objetivo}.")