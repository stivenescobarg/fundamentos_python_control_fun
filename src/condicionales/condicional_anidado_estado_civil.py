# condicional_anidado_estado_civil.py

# Programa que clasifica una persona

# Variables
edad = 30
estado_civil = "soltero"

# Primer condicional
if edad >= 18:

    # Segundo condicional
    if estado_civil == "casado":
        print("Eres un adulto casado.")

    else:
        print("Eres un adulto soltero.")

else:
    print("Eres menor de edad.")