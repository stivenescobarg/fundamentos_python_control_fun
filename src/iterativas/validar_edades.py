# validar_edades.py
# Ejemplo: Validar una lista de edades con for/else

def validar_edades(lista_edades):
    for edad in lista_edades:
        # Si encontramos un valor inválido, rompemos el bucle
        if not isinstance(edad, int) or edad < 0:
            print(f"Edad inválida encontrada: {edad}")
            break
    else:
        # El else se ejecuta solo si ninguna edad fue inválida
        print("Todas las edades son válidas")
        return True

    return False

# Prueba con lista válida → el else se ejecuta
validar_edades([25, 17, 30, 42])

# Prueba con lista inválida → el else NO se ejecuta
validar_edades([25, -3, 30, 42])