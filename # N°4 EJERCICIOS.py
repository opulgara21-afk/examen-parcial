# el siguiente codigo simula un cajero automatico, pide usuario, monto a retirar, valida que el 
# monto sea numrico,que no se anegativo y que no sea mayor a el saldo disponible y muestra los errores
# segun la validacion que falle y si sale bien todo muestra muestra el saldo que  te quedo des´pues de retirar.

def cajero_automatico():
   
    try:
        saldo = int(input("Ingrese el saldo inicial: "))
    except ValueError:
        print("Error: Debe ingresar un número válido para el saldo inicial.")
        return

    try:
        monto = int(input("Ingrese el monto a retirar: "))
    except ValueError:
        print("Error: Debe ingresar un número válido para el monto a retirar.")
        return

    if monto < 0:
        print("Error: No se permiten valores negativos.")
        return

    if monto > saldo:
        print("Error: Fondos insuficientes.")
        return

    saldo -= monto
    print(f"Retiro exitoso. Saldo restante: {saldo}")
