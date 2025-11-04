import unittest
from modelo.producto_control import ProductoDeControl
from modelo.producto import Producto

class TestProductoControl(unittest.TestCase):
    def setUp(self):
        self.producto_control = ProductoDeControl("79595", "mata cosos", "cada 15 días", 1200)

    def test_creacion_producto_control(self):
        self.assertEqual(self.producto_control.nombre, "mata cosos")
        self.assertEqual(self.producto_control.precio, 1200)
        self.assertEqual(self.producto_control.registro_ICA, "79595")
        self.assertEqual(self.producto_control.frecuencia_aplicacion, "cada 15 días")

    def test_herencia_de_producto(self):
        self.assertTrue(isinstance(self.producto_control, Producto))
        self.assertTrue(issubclass(ProductoDeControl, Producto))

    def test_registro_ICA_vacio(self):
        if not self.producto_control.registro_ICA:
            self.fail("El registro ICA no puede estar vacío.")

    def test_frecuencia_vacia(self):
        if not isinstance(self.producto_control.frecuencia_aplicacion, str) or not self.producto_control.frecuencia_aplicacion:
            self.fail("La frecuencia de aplicación debe ser una cadena no vacía.")

    def test_precio_es_numerico(self):
        self.assertIsInstance(self.producto_control.precio, (int, float), "El precio debe ser numérico.")




if __name__ == '__main__':
    unittest.main()
