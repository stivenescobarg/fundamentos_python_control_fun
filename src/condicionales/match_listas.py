# match_listas.py

# Programa que analiza listas usando match-case

# Lista de números
numeros = [1, 2, 3, 4]

# Evaluación de patrones
match numeros:

    case []:
        print("La lista está vacía.")

    case [uno]:
        print(f"Un solo elemento: {uno}.")

    case [uno, dos]:
        print(f"Dos elementos: {uno} y {dos}.")

    case [uno, *resto]:
        print(f"Primer elemento: {uno}, resto de la lista: {resto}.")