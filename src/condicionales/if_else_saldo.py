# if_else_saldo.py

# Programa que simula un retiro bancario

# Variables del saldo y retiro
saldo = 300
retiro = 500

# Verifica si hay suficiente saldo
if saldo >= retiro:
    saldo -= retiro
    print("Retiro exitoso.")
    print(f"Nuevo saldo: {saldo}")
else:
    print("Fondos insuficientes.")
    print(f"Saldo actual: {saldo}")