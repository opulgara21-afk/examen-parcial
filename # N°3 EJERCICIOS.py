# EL EJERCICIO N° 3 PIDE UNA FUNCION QUE RECIBA NUMEROS ENTEROS USANDO *args
# Y OTROS PARAMETROS COMO **kwargs ESTOS DETERMINAN SI SE MUESTRAN LOS NUMEROS PARES, IMPARES O AMBOS
# ESTE CODIGO DEBE IMPRIMIR LOS NUMEROS ENCONTRADOS Y LA CANTIDAD TOTAL DE CADA TIPO.

def analizar_numeros(*args, **kwargs):

    mostrar_pares = kwargs.get('mostrar_pares', True)
    mostrar_impares = kwargs.get('mostrar_impares', True)

    pares = [n for n in args if n % 2 == 0]
    impares = [n for n in args if n % 2 != 0]

    if mostrar_pares:
        print(f"Números pares: {', '.join(map(str, pares))} (Total: {len(pares)})")
    if mostrar_impares:
        print(f"Números impares: {', '.join(map(str, impares))} (Total: {len(impares)})")
        
       