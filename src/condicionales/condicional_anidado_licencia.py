# condicional_anidado_licencia.py

# Programa que verifica licencia de conducir

# Variables
edad = 16
permiso_padres = True

# Primer condicional
if edad >= 18:
    print("Puedes obtener la licencia de conducir.")

else:

    # Segundo condicional
    if edad >= 16:

        # Tercer condicional
        if permiso_padres:
            print("Puedes obtener la licencia con permiso de tus padres.")

        else:
            print("Necesitas el permiso de tus padres para obtener la licencia.")

    else:
        print("Eres demasiado joven para conducir.")