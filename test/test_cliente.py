import unittest

from modelo.cliente import Cliente

class TestCliente(unittest.TestCase):
    def test_crear_correcta(self):
        cliente = Cliente('manuel', '1089939393')
        self.assertEqual(cliente.nombre,"manuel")
        self.assertEqual(cliente.cedula,"1089939393")# add assertion here

    def test_verificar_nombre_vacio(self):
        cliente = Cliente("manuel", '1089939393')
        if not cliente.nombre.strip():
            self.fail("falta nombre de cliente")

    def test_verificar_cedula_vacio(self):
        cliente = Cliente("manuel", '1089939393')
        if not cliente.cedula.strip():
            self.fail("falta numero de cedula")

    def test_verificar_cedula_solonumeros(self):
        cliente = Cliente("manuel", '1089939393')
        if not cliente.cedula.isdigit():
            self.fail("falta cedula con letras")

    def test_verificar_nombre_sololetras(self):
        cliente = Cliente('manuel', '1089939393')
        if any(ch.isdigit() for ch in cliente.nombre):
            self.fail("nombre con letras")




if __name__ == '__main__':
    unittest.main()
