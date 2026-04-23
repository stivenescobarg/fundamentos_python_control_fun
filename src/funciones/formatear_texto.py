# formatear_texto.py
# Ejemplo: Función que combina todos los tipos de parámetros

def formatear_texto(texto, mayusculas=False, prefijo="", sufijo="", separador=" "):
    # Aplicar mayúsculas si se solicita
    if mayusculas:
        texto = texto.upper()

    # Dividir el texto en palabras
    palabras = texto.split()

    # Aplicar prefijo y sufijo a cada palabra con comprensión de lista
    palabras_formateadas = [f"{prefijo}{palabra}{sufijo}" for palabra in palabras]

    # Unir las palabras con el separador especificado
    resultado = separador.join(palabras_formateadas)

    return resultado

texto_original = "python es un lenguaje versátil"

# Uso básico — sin modificaciones
print(formatear_texto(texto_original))
# python es un lenguaje versátil

# Solo mayúsculas
print(formatear_texto(texto_original, mayusculas=True))
# PYTHON ES UN LENGUAJE VERSÁTIL

# Añadir prefijo y sufijo
print(formatear_texto(texto_original, prefijo="«", sufijo="»"))
# «python» «es» «un» «lenguaje» «versátil»

# Cambiar el separador
print(formatear_texto(texto_original, separador="-"))
# python-es-un-lenguaje-versátil

# Combinación de todas las opciones
print(formatear_texto(texto_original, mayusculas=True, prefijo="#", sufijo="!", separador="..."))
# #PYTHON!...#ES!...#UN!...#LENGUAJE!...#VERSÁTIL!