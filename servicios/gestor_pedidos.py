"""Gestor de pedidos: cola de prioridad, pila de deshacer y tabla de pedidos."""
from typing import Iterator, Optional

from estructuras.cola_prioridad import ColaPrioridad
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from modelo.operacion import Operacion
from modelo.pedido import EstadoPedido, Pedido
from servicios.directorio_clientes import DirectorioClientes


class GestorPedidos:
    """Crea, asigna, cancela y deshace operaciones sobre pedidos."""

    def __init__(self, directorio: DirectorioClientes) -> None:
        """Crea el gestor asociado a un directorio de clientes."""
        self._directorio: DirectorioClientes = directorio
        self._cola: ColaPrioridad[Pedido] = ColaPrioridad()
        self._pedidos: TablaHash[Pedido] = TablaHash()
        self._operaciones: Pila[Operacion] = Pila()
        self._siguiente_id: int = 1

    def crear_pedido(self, codigo_cliente: int, descripcion: str, valor: float,
                     barrio_destino: str, urgente: bool) -> Pedido:
        """Crea un pedido, lo agrega al historial del cliente y a la cola."""
        cliente = self._directorio.buscar(codigo_cliente)
        if cliente is None:
            raise ValueError("No existe un cliente con código " + str(codigo_cliente))
        if valor < 0:
            raise ValueError("El valor del pedido no puede ser negativo")
        pedido = Pedido(self._siguiente_id, codigo_cliente, descripcion, valor,
                        barrio_destino, urgente)
        self._siguiente_id += 1
        cliente.agregar_pedido(pedido)
        self._pedidos.insertar(pedido.id, pedido)
        self._cola.encolar(pedido, urgente)
        self._operaciones.apilar(Operacion(Operacion.CREAR_PEDIDO, pedido, None))
        return pedido

    def asignar_siguiente(self) -> Optional[Pedido]:
        """Desencola el pedido que corresponde y lo pasa a ASIGNADO."""
        if self._cola.esta_vacia():
            return None
        pedido = self._cola.desencolar()
        anterior = pedido.estado
        pedido.estado = EstadoPedido.ASIGNADO
        self._operaciones.apilar(Operacion(Operacion.CAMBIAR_ESTADO, pedido, anterior))
        return pedido

    def entregar_pedido(self, id_pedido: int) -> Pedido:
        """Marca como ENTREGADO un pedido que estaba ASIGNADO."""
        pedido = self._obtener(id_pedido)
        if pedido.estado != EstadoPedido.ASIGNADO:
            raise ValueError("Solo se pueden entregar pedidos ASIGNADOS")
        pedido.estado = EstadoPedido.ENTREGADO
        self._operaciones.apilar(
            Operacion(Operacion.CAMBIAR_ESTADO, pedido, EstadoPedido.ASIGNADO))
        return pedido

    def cancelar_pedido(self, id_pedido: int) -> Pedido:
        """Cancela un pedido EN_ESPERA o ASIGNADO."""
        pedido = self._obtener(id_pedido)
        anterior = pedido.estado
        if anterior == EstadoPedido.ENTREGADO or anterior == EstadoPedido.CANCELADO:
            raise ValueError("El pedido ya está " + anterior.value)
        if anterior == EstadoPedido.EN_ESPERA:
            self._cola.eliminar(pedido)
        pedido.estado = EstadoPedido.CANCELADO
        self._operaciones.apilar(Operacion(Operacion.CANCELAR_PEDIDO, pedido, anterior))
        return pedido

    def deshacer(self) -> Optional[Operacion]:
        """Revierte la última operación; retorna None si no hay nada que deshacer."""
        if self._operaciones.esta_vacia():
            return None
        operacion = self._operaciones.desapilar()
        pedido = operacion.dato_afectado
        if operacion.tipo == Operacion.CREAR_PEDIDO:
            # Se anula el pedido recién creado: sale de la cola, del historial y de la tabla.
            if pedido.estado == EstadoPedido.EN_ESPERA:
                self._cola.eliminar(pedido)
            cliente = self._directorio.buscar(pedido.codigo_cliente)
            if cliente is not None:
                cliente.historial.eliminar(pedido)
            self._pedidos.eliminar(pedido.id)
            pedido.estado = EstadoPedido.CANCELADO
        else:
            # Cancelar o cambiar estado: se restaura el estado anterior.
            pedido.estado = operacion.estado_anterior
            if operacion.estado_anterior == EstadoPedido.EN_ESPERA:
                # Vuelve a la cola (queda al final de su grupo de prioridad).
                self._cola.encolar(pedido, pedido.urgente)
        return operacion

    def ultima_operacion(self) -> Optional[Operacion]:
        """Retorna la última operación sin deshacerla (o None)."""
        if self._operaciones.esta_vacia():
            return None
        return self._operaciones.cima()

    def buscar_pedido(self, id_pedido: int) -> Optional[Pedido]:
        """Busca un pedido por id con la tabla hash."""
        return self._pedidos.buscar(id_pedido)

    def cola_de_espera(self) -> Iterator[Pedido]:
        """Recorre los pedidos en espera en orden de atención."""
        for pedido in self._cola:
            yield pedido

    def cantidad_en_espera(self) -> int:
        """Cantidad de pedidos en espera."""
        return len(self._cola)

    def _obtener(self, id_pedido: int) -> Pedido:
        """Busca un pedido o lanza ValueError."""
        pedido = self._pedidos.buscar(id_pedido)
        if pedido is None:
            raise ValueError("No existe el pedido #" + str(id_pedido))
        return pedido
