from modelo.producto_control import ProductoDeControl

class ControlPlagas(ProductoDeControl):
    def __init__(self, registro_ICA, nombre, frecuencia_aplicacion, precio, periodo_carencia):
        super().__init__(registro_ICA, nombre, frecuencia_aplicacion, precio)
        self.periodo_carencia = periodo_carencia  # Atributo propio

    def __str__(self):
        return (
            f"{self.nombre} (Registro ICA: {self.registro_ICA}, "
            f"Frecuencia: {self.frecuencia_aplicacion}, "
            f"Periodo de carencia: {self.periodo_carencia} días, "
            f"Precio: ${self.precio:.2f})"
        )


