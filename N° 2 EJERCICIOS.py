# EL EJERCICIO N°2 PIDE UNA FUNCION QUE RECIBA EL VALOR Y CALCULE EL IMPUESTO
#EL IMPUESTO FIJADO ES EL 19%, INICIALMENTE EL CODIGO PIDE A EL USUARIO 
# COLOCAR 3 VALORES DE PRODUCTOS Y MUESTRA EL VALOR FINAL CON IMPUESTOS INCLUIDOS.
def calcular_impuesto(valor, impuesto=19):
    return valor + (valor * impuesto / 100)
precios_con_impuesto = []
for i in range(3):
    precio = float(input(f"Ingrese el precio del producto {i+1} "))
    total = calcular_impuesto(precio)  
    precios_con_impuesto.append(total)
    print(f"Precio con impuesto incluido: ${total:.0f} COP")

total_final = sum(precios_con_impuesto)
print(f"\nTotal a pagar con impuestos incluidos: ${total_final:.0f} COP")