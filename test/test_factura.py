import unittest
from modelo.cliente import Cliente
from modelo.factura import Factura
from modelo.antibiotico import Antibiotico

class TestFactura(unittest.TestCase):

    def setUp(self):
        self.cliente = Cliente("choclo", "1234567890")
        self.factura = Factura(self.cliente)

    def test_creacion_factura(self):
        self.assertEqual(self.factura.cliente.nombre, "choclo")
        self.assertEqual(self.factura.cliente.cedula, "1234567890")
        self.assertEqual(len(self.factura.productos), 0)

    def test_agregar_producto(self):
        producto = Antibiotico("Agua", "10ml/100kg", "Bovinos", 50000)

        self.factura.agregar_producto(producto, cantidad=2)

        self.assertEqual(len(self.factura.productos), 1)
        self.assertEqual(self.factura.productos[0]["producto"].nombre, "Agua")
        self.assertEqual(self.factura.productos[0]["cantidad"], 2)

    def test_calcular_total(self):
        cliente = Cliente("Juan", "12345")
        factura = Factura(cliente)

        p1 = Antibiotico("Agua", "10ml/100kg", "Bovinos", 50000)
        p2 = Antibiotico("Terramicina", "8ml/100kg", "Porcinos", 30000)

        factura.agregar_producto(p1, 2)
        factura.agregar_producto(p2, 1)

        total = factura.calcular_total()

        assert total == 130000

    def test_factura_sin_productos_total_cero(self):
        self.assertEqual(self.factura.calcular_total(), 0)


if __name__ == "__main__":
    unittest.main()

