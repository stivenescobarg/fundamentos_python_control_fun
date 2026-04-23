# match_edad.py

# Programa que clasifica personas según la edad

# Variable con la edad
edad = 20

# Uso de match-case con guardas
match edad:

    case edad if edad < 18:
        print("Eres menor de edad.")

    case edad if edad >= 18 and edad < 65:
        print("Eres adulto.")

    case edad if edad >= 65:
        print("Eres adulto mayor.")