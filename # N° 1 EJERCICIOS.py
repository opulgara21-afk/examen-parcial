# el ejercicio n° 1 pide que se ingrese un numero positivo,
#  ya que todas van de 1 a 10 la tabla mas larga generada sera la rpimera que se imprima.
numero = int(input("Digite un número entero positivo: "))

tabla_mas_larga = 0
numero_tabla_larga = 0

for i in range(1, numero + 1):
    print(f"\nTabla del {i}")
    for j in range(1, 11):
       print(f"{i} x {j} = {i * j}")
    if 10 > tabla_mas_larga:
        tabla_mas_larga = 10
        numero_tabla_larga = i

print(f"\nLa tabla más larga fue la del número {numero_tabla_larga} con {tabla_mas_larga} elementos.")