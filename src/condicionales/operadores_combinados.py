

# Programa que verifica licencia de conducir

# Variables del usuario
edad = 17
permiso_parental = True

# Evaluación de condiciones combinadas
if (edad >= 18) or (edad >= 16 and permiso_parental):
    print("Puedes obtener la licencia de conducir.")

else:
    print("No cumples los requisitos para la licencia.")