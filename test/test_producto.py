import unittest
from modelo.producto import Producto


class TestProducto(unittest.TestCase):
    def test_crear_correctamente(self):
        producto = Producto("Fertilizante A", 25000)
        self.assertEqual(producto.nombre, "Fertilizante A")
        self.assertEqual(producto.precio, 25000)

    def test_verificar_producto_vacio(self):
        producto = Producto("Fertilizante A", 250000)
        if not producto.nombre.strip():
            self.fail("falta nombre del producto")

    def test_verificar_precio_vacio(self):
        producto = Producto("Fertilizante A", 25000)
        if producto.precio is None :
            self.fail("falta precio del producto")

    def test_verificar_precio_negativo(self):
        producto = Producto("Fertilizante A", 25000)
        if producto.precio < 0:
            self.fail("precio negativo del producto")

    def test_verificar_precio_solonumeros(self):
        producto = Producto("Fertilizante A", 25000)
        if not type(producto.precio) is int:
            self.fail("precio con letras")








if __name__ == '__main__':
    unittest.main()
