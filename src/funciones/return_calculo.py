# return_calculo.py
# Ejemplo: Función de cálculo con parámetro predeterminado y return

def calcular_precio_con_iva(precio_base, tasa_iva=0.21):
    # Calcula el precio incluyendo el IVA
    return precio_base * (1 + tasa_iva)

# Con tasa por defecto (21%)
precio_final = calcular_precio_con_iva(100)
print(f"Precio con IVA: {precio_final} €")  # 121.0 €

# Con tasa personalizada (10%)
precio_reducido = calcular_precio_con_iva(100, 0.10)
print(f"Precio con IVA reducido: {precio_reducido} €")  # 110.0 €