# cortocircuito_operacion.py

# Programa que optimiza operaciones lógicas

# Variables booleanas
usuario_esta_autenticado = False
tiene_permiso_avanzado = True

# Condición con evaluación de cortocircuito
if usuario_esta_autenticado and tiene_permiso_avanzado:
    print("Operación permitida.")