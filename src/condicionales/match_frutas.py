# Programa que identifica una fruta usando match-case

# Solicita una fruta al usuario
fruta = input("Introduzca una fruta: ")

# Evalúa la fruta ingresada
match fruta:
    case "manzana":
        print("La fruta es una manzana.")

    case "naranja":
        print("La fruta es una naranja.")

    case "plátano":
        print("La fruta es un plátano.")

    # Caso por defecto
    case _:
        print("Fruta desconocida.")