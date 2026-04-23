# validar_formulario.py
# Ejemplo integrado: Sistema de validación de formularios con pass y else

def validar_formulario(datos):
    campos_requeridos = ["nombre", "email", "edad"]
    errores = []

    # Verificar que todos los campos requeridos existen y no están vacíos
    for campo in campos_requeridos:
        if campo not in datos:
            errores.append(f"Falta el campo requerido: {campo}")
            break
        elif not datos[campo]:  # Campo vacío
            errores.append(f"El campo {campo} no puede estar vacío")
            break
    else:
        # Solo llegamos aquí si todos los campos requeridos están presentes
        # Ahora validamos el formato de cada campo

        if "@" not in datos["email"]:
            errores.append("Email inválido")

        try:
            edad = int(datos["edad"])
            if edad < 18 or edad > 120:
                errores.append("La edad debe estar entre 18 y 120")
        except ValueError:
            errores.append("La edad debe ser un número")

    # Validación de campo opcional: teléfono
    if "telefono" in datos:
        if not datos["telefono"].isdigit():
            errores.append("El teléfono debe contener solo dígitos")
    else:
        pass  # El teléfono es opcional, explícitamente no hacemos nada

    if errores:
        return {"valido": False, "errores": errores}
    else:
        return {"valido": True}

# Formulario válido
formulario1 = {
    "nombre": "Ana García",
    "email": "ana@ejemplo.com",
    "edad": "28"
}

# Formulario con errores
formulario2 = {
    "nombre": "Carlos López",
    "email": "carlosejemplo.com",  # Falta @
    "edad": "17"                   # Menor de 18
}

print(validar_formulario(formulario1))
print(validar_formulario(formulario2))