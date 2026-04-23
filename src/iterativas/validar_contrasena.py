# validar_contrasena.py
# Ejemplo: Validar contraseña recorriendo sus caracteres con continue

def validar_contrasena(contrasena):
    # Requisito mínimo de longitud
    if len(contrasena) < 8:
        return False

    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_numero = False

    for caracter in contrasena:
        if caracter.isupper():
            tiene_mayuscula = True
            continue  # Ya verificamos este requisito, pasamos al siguiente carácter

        if caracter.islower():
            tiene_minuscula = True
            continue  # Ídem

        if caracter.isdigit():
            tiene_numero = True

    # La contraseña es válida solo si cumple los tres requisitos
    return tiene_mayuscula and tiene_minuscula and tiene_numero

# Probamos varias contraseñas
contrasenas = ["abc123", "Password", "Password1", "pass123", "PASS123"]
for pwd in contrasenas:
    if validar_contrasena(pwd):
        print(f"'{pwd}' es válida")
    else:
        print(f"'{pwd}' NO es válida")