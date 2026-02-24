print("=== SISTEMA BÁSICO DE INVENTARIO ===")

#Datos del producto (variables)
nombre_producto = "Mouse Gamer"
precio = 80000.0
stock = 5
activo = True

#Menú
print("\nSeleccione una opción:")
print("1. Ver producto")
print("2. Vender producto")
print("3. Agregar stock")

opcion = int(input("Ingrese el número de la opción: "))


if opcion == 1:
    print("\n--- INFORMACIÓN DEL PRODUCTO ---")
    print("Nombre:", nombre_producto)
    print("Precio:", precio)
    print("Stock disponible:", stock)

elif opcion == 2:
    print("\n--- VENTA DE PRODUCTO ---")

    if stock > 0:
        stock = stock - 1
        print("Venta realizada con éxito")
        print("Stock restante:", stock)
    else:
        print("No hay stock disponible")

elif opcion == 3:
    print("\n--- AGREGAR STOCK ---")
    cantidad = int(input("Ingrese la cantidad a agregar: "))
    
    if cantidad > 0:
        stock = stock + cantidad
        print("Stock actualizado:", stock)
    else:
        print("Cantidad inválida")

else:
    print("Opción no válida")