

from modelo.sistema_facturacion import SistemaFacturacion

def mostrar_menu():
    print("\n MENÚ FACTURACIÓN AGRÍCOLA")
    print("1. Registrar cliente")
    print("2. Crear factura para cliente")
    print("3. Agregar producto a factura")
    print("4. Mostrar factura actual")
    print("5. Finalizar factura")
    print("0. Salir")

def main():
    sistema = SistemaFacturacion()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del cliente: ")
            cedula = input("Cédula del cliente: ")
            sistema.registrar_cliente(nombre, cedula)
            print(" Cliente registrado")

        elif opcion == "2":
            if not sistema.clientes:
                print("Primero debe registrar un cliente.")
                continue
            print("\nClientes disponibles:")
            for i, cliente in enumerate(sistema.clientes):
                print(f"{i+1}. {cliente.nombre} - {cliente.cedula}")
            idx = int(input("Seleccione el cliente: ")) - 1
            sistema.crear_factura(sistema.clientes[idx])
            print(" Factura creada.")

        elif opcion == "3":
            if not sistema.factura_actual:
                print("Cree una factura primero.")
                continue
            print("\nProductos disponibles:")
            for i, producto in enumerate(sistema.productos):
                print(f"{i+1}. {producto}")
            idx = int(input("Seleccione producto: ")) - 1
            cantidad = int(input("Cantidad: "))
            sistema.agregar_producto_a_factura(sistema.productos[idx], cantidad)
            print(" Producto agregado.")

        elif opcion == "4":
            if sistema.factura_actual:
                print("\n FACTURA ACTUAL:")
                print(sistema.factura_actual)
            else:
                print("⚠ No hay factura creada.")

        elif opcion == "5":
            factura = sistema.finalizar_factura()
            if factura:
                print("\n FACTURA FINALIZADA:")
                print(factura)
            else:
                print(" No hay factura para finalizar.")

        elif opcion == "0":
            print(" Saliendo...")
            break

        else:
            print(" Opción inválida.")

main()
