from modelo.producto import Producto

class ProductoDeControl(Producto):
    def __init__(self, registro_ICA, nombre, frecuencia_aplicacion, precio):
        super().__init__(nombre, precio)
        self.registro_ICA = registro_ICA
        self.frecuencia_aplicacion = frecuencia_aplicacion

    def __str__(self):
        return (
            f"{self.nombre} (Registro ICA: {self.registro_ICA}, "
            f"Frecuencia: {self.frecuencia_aplicacion}, Precio: ${self.precio:.2f})"
        )




