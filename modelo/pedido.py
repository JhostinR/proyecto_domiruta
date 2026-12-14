"""Modelo de pedido."""
from enum import Enum


class EstadoPedido(Enum):
    """Estados posibles de un pedido."""

    EN_ESPERA = "EN_ESPERA"
    ASIGNADO = "ASIGNADO"
    ENTREGADO = "ENTREGADO"
    CANCELADO = "CANCELADO"


class Pedido:
    """Pedido de un cliente de DomiRuta."""

    def __init__(self, id_pedido: int, codigo_cliente: int, descripcion: str,
                 valor: float, barrio_destino: str, urgente: bool = False,
                 estado: EstadoPedido = EstadoPedido.EN_ESPERA) -> None:
        """Crea un pedido (por defecto EN_ESPERA)."""
        self._id: int = id_pedido
        self._codigo_cliente: int = codigo_cliente
        self._descripcion: str = descripcion
        self._valor: float = valor
        self._barrio_destino: str = barrio_destino
        self._urgente: bool = urgente
        self._estado: EstadoPedido = estado

    @property
    def id(self) -> int:
        """Identificador del pedido."""
        return self._id

    @property
    def codigo_cliente(self) -> int:
        """Código del cliente dueño del pedido."""
        return self._codigo_cliente

    @property
    def descripcion(self) -> str:
        """Descripción del pedido."""
        return self._descripcion

    @property
    def valor(self) -> float:
        """Valor del pedido."""
        return self._valor

    @property
    def barrio_destino(self) -> str:
        """Barrio de entrega."""
        return self._barrio_destino

    @property
    def urgente(self) -> bool:
        """True si el pedido es urgente."""
        return self._urgente

    @property
    def estado(self) -> EstadoPedido:
        """Estado actual."""
        return self._estado

    @estado.setter
    def estado(self, nuevo: EstadoPedido) -> None:
        """Cambia el estado."""
        self._estado = nuevo

    def __eq__(self, otro: object) -> bool:
        """Dos pedidos son iguales si tienen el mismo id."""
        if not isinstance(otro, Pedido):
            return NotImplemented
        return self._id == otro._id

    def __str__(self) -> str:
        """Texto legible del pedido."""
        prioridad = "URGENTE" if self._urgente else "normal"
        return ("Pedido #" + str(self._id) + " | cliente " + str(self._codigo_cliente)
                + " | " + self._descripcion + " | $" + str(self._valor)
                + " | " + self._barrio_destino + " | " + prioridad
                + " | " + self._estado.value)
