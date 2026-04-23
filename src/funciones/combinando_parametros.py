# combinando_parametros.py
# Ejemplo: Combinando parámetros posicionales, con default y por nombre

def calcular_pago(horas, tarifa=15, moneda="EUR"):
    total = horas * tarifa
    return f"{total} {moneda}"

# Diferentes formas válidas de llamar a la función
pago1 = calcular_pago(40)                          # Solo posicional — usa defaults
pago2 = calcular_pago(35, 20)                      # Posicional + posicional
pago3 = calcular_pago(30, moneda="USD")            # Posicional + por nombre
pago4 = calcular_pago(horas=25, tarifa=18, moneda="GBP")  # Todo por nombre

print(pago1)  # 600 EUR
print(pago2)  # 700 EUR
print(pago3)  # 450 USD
print(pago4)  # 450 GBP