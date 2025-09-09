def total_productos(lista):

    return len(lista)


def precio_promedio(lista):
   
    if not lista:
        return 0
    total = sum(producto["precio"] for producto in lista)
    return total / len(lista)


def producto_mas_caro(lista):
    
    if not lista:
        return None
    return max(lista, key=lambda x: x["precio"])


def producto_mas_barato(lista):
   
    if not lista:
        return None
    return min(lista, key=lambda x: x["precio"])


def ingresar_productos():
   
    productos = []

    print("=== Ingrese los productos (escriba 'fin' para terminar) ===")
    while True:
        nombre = input("Nombre del producto: ")
        if nombre.lower() == "fin":
            break
        try:
            precio = float(input("Precio del producto: "))
            if precio < 0:
                print("Error: El precio no puede ser negativo.")
                continue
        except ValueError:
            print("Error: Debe ingresar un precio numérico.")
            continue

        productos.append({"nombre": nombre, "precio": precio})

    if not productos:
        print("No se ingresaron productos.")
        return

    print("\n=== REPORTE FINAL ===")
    print(f"Total de productos: {total_productos(productos)}")
    print(f"Precio promedio: ${precio_promedio(productos):,.2f}")

    caro = producto_mas_caro(productos)
    print(f"Producto más caro: {caro['nombre']} (${caro['precio']:,.2f})")

    barato = producto_mas_barato(productos)
    print(f"Producto más barato: {barato['nombre']} (${barato['precio']:,.2f})")

    print("\nProductos ordenados de mayor a menor precio:")
    productos_ordenados = sorted(productos, key=lambda x: x["precio"], reverse=True)
    for p in productos_ordenados:
        print(f"- {p['nombre']}: ${p['precio']:,.2f}")

if __name__ == "__main__":
    ingresar_productos()

