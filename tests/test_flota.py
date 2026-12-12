import unittest

from gestion_contenedores.flota import Flota
from gestion_contenedores.contenedor import Contenedor
from gestion_contenedores.caracteristicas import CaracteristicasCisterna


class TestFlota(unittest.TestCase):

    def setUp(self):
        caracteristicas = CaracteristicasCisterna(
            certificado_adr=True,
            certificado_csc=True,
            dispone_rompeolas=True,
            capacidad=25000,
            calentar=False
        )

        self.contenedor = Contenedor(
            _identificador="C001",
            _caracteristicas=caracteristicas,
            _limpio=True
        )

        self.flota = Flota(
            _contenedores={"C001": self.contenedor},
            _viajes={},
            _pedidos={}
        )

    def test_obtener_contenedor_existente(self):
        self.assertIs(
            self.flota.obtener_contenedor("C001"),
            self.contenedor
        )

    def test_obtener_contenedor_inexistente(self):
        with self.assertRaises(KeyError):
            self.flota.obtener_contenedor("C002")
