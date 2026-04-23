# scope_variables.py
# Ejemplo: Ámbito (scope) de variables dentro de funciones

def calcular_descuento(precio, porcentaje=10):
    # 'descuento' y 'precio_final' SOLO existen dentro de esta función
    descuento = precio * (porcentaje / 100)
    precio_final = precio - descuento
    return precio_final  # Debemos retornarlo para usarlo fuera

precio_con_descuento = calcular_descuento(100)
print(f"Precio con descuento: {precio_con_descuento}")  # 90.0

# Intentar acceder a 'descuento' fuera de la función daría un NameError
# print(descuento)  # ← ERROR: 'descuento' no existe fuera de la función