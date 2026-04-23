# return_transformacion.py
# Ejemplo: Funciones que transforman datos de un formato a otro

def formato_nombre(nombre, apellido):
    # Transforma "ana garcía" → "GARCÍA, Ana"
    return f"{apellido.upper()}, {nombre.capitalize()}"

print(formato_nombre("ana", "garcía"))   # GARCÍA, Ana
print(formato_nombre("juan", "pérez"))   # PÉREZ, Juan