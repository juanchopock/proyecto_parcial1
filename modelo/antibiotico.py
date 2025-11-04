from modelo.producto import Producto

class Antibiotico(Producto):
    def __init__(self, nombre, dosis, tipo_animal, precio):
        super().__init__(nombre, precio)
        self.dosis = dosis
        self.tipo_animal = tipo_animal

    def __str__(self):
        return (
            f"{self.nombre} (Dosis: {self.dosis}, "
            f"Tipo animal: {self.tipo_animal}, "
            f"Precio: ${self.precio:.2f})"
        )
