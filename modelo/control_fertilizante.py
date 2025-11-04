from modelo.producto_control import ProductoDeControl

class ControlFertilizante(ProductoDeControl):
    def __init__(self, registro_ICA, nombre, frecuencia_aplicacion, precio, fecha_ultima_aplicacion):
        super().__init__(registro_ICA, nombre, frecuencia_aplicacion, precio)
        self.fecha_ultima_aplicacion = fecha_ultima_aplicacion

    def __str__(self):
        return (
            f"{self.nombre} (Registro ICA: {self.registro_ICA}, "
            f"Frecuencia: {self.frecuencia_aplicacion}, "
            f"Última aplicación: {self.fecha_ultima_aplicacion}, "
            f"Precio: ${self.precio:.2f})"
        )


