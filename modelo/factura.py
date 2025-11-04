from datetime import datetime

class Factura:
    def __init__(self, cliente):
        self.cliente = cliente
        self.productos = []
        self.fecha = datetime.now()

    def agregar_producto(self, producto, cantidad=1):
        self.productos.append({
            "producto": producto,
            "cantidad": cantidad
        })

    def calcular_total(self):
        return sum(item["producto"].precio * item["cantidad"] for item in self.productos)

    def __str__(self):
        productos_str = ""
        for item in self.productos:
            producto = item["producto"]
            productos_str += (
                f"- {producto.nombre} x{item['cantidad']} "
                f"= ${producto.precio * item['cantidad']:.2f}\n"
            )

        return (
            f"Factura\n"
            f"Cliente: {self.cliente.nombre} (Cédula: {self.cliente.cedula})\n"
            f"Fecha: {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"Productos:\n{productos_str}"
            f"Total a pagar: ${self.calcular_total():.2f}"
        )