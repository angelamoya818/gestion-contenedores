from dataclasses import dataclass

from gestion_contenedores.contenedor import Contenedor
from gestion_contenedores.pedido import Pedido
from gestion_contenedores.viaje import Viaje


@dataclass
class Flota:
    _contenedores: dict[str, Contenedor]
    _viajes: dict[str, Viaje]
    _pedidos: dict[str, Pedido]

    def obtener_contenedor(self, identificador: str) -> Contenedor:
        return self._contenedores[identificador]
