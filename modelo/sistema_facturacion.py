

from modelo.cliente import Cliente
from modelo.factura import Factura
from modelo.control_fertilizante import ControlFertilizante
from modelo.control_plaga import ControlPlagas
from modelo.antibiotico import Antibiotico

class SistemaFacturacion:
    def __init__(self):
        self.clientes = []
        self.factura_actual = None
        self.productos = []
        self._cargar_productos_predeterminados()

    def _cargar_productos_predeterminados(self):
        self.productos.append(ControlFertilizante(
            registro_ICA="F001",
            nombre="Fertilizante Nitrogenado",
            frecuencia_aplicacion="Cada 30 días",
            precio=25000,
            fecha_ultima_aplicacion="2025-01-15"
        ))

        self.productos.append(ControlPlagas(
            registro_ICA="P010",
            nombre="Insecticida Orgánico",
            frecuencia_aplicacion="Cada 15 días",
            precio=18000,
            periodo_carencia=7
        ))

        self.productos.append(Antibiotico(
            nombre="Antibiótico Bovino",
            dosis="500Kg",
            tipo_animal="Bovino",
            precio=35000
        ))

    def registrar_cliente(self, nombre, cedula):
        cliente = Cliente(nombre, cedula)
        self.clientes.append(cliente)
        return cliente

    def crear_factura(self, cliente):
        self.factura_actual = Factura(cliente)
        return self.factura_actual

    def agregar_producto_a_factura(self, producto, cantidad):
        if self.factura_actual:
            self.factura_actual.agregar_producto(producto, cantidad)
        else:
            raise Exception("No hay una factura activa. Cree una primero.")

    def finalizar_factura(self):
        if self.factura_actual:
            factura_finalizada = self.factura_actual
            self.factura_actual = None  # Vaciar para una nueva compra
            return factura_finalizada
        return None

