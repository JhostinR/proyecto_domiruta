"""Modelo de operación registrada para poder deshacerla."""
from typing import Optional

from modelo.pedido import EstadoPedido, Pedido


class Operacion:
    """Operación del operador que se apila para poder deshacerse."""

    CREAR_PEDIDO = "CREAR_PEDIDO"
    CANCELAR_PEDIDO = "CANCELAR_PEDIDO"
    CAMBIAR_ESTADO = "CAMBIAR_ESTADO"

    def __init__(self, tipo: str, dato_afectado: Pedido,
                 estado_anterior: Optional[EstadoPedido] = None) -> None:
        """Crea la operación con el pedido afectado y su estado previo."""
        self._tipo: str = tipo
        self._dato_afectado: Pedido = dato_afectado
        self._estado_anterior: Optional[EstadoPedido] = estado_anterior

    @property
    def tipo(self) -> str:
        """Tipo de operación."""
        return self._tipo

    @property
    def dato_afectado(self) -> Pedido:
        """Pedido sobre el que se operó."""
        return self._dato_afectado

    @property
    def estado_anterior(self) -> Optional[EstadoPedido]:
        """Estado del pedido antes de la operación."""
        return self._estado_anterior

    def __str__(self) -> str:
        """Texto legible de la operación."""
        return self._tipo + " -> pedido #" + str(self._dato_afectado.id)
