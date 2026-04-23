# if_elif_edad.py

# Programa que clasifica personas por edad

# Variable con la edad
edad = 45

# Verifica el rango de edad
if edad < 18:
    print("Eres menor de edad.")

elif 18 <= edad < 65:
    print("Eres adulto.")

else:
    print("Eres mayor de 65 años.")