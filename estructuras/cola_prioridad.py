"""Cola de prioridad con dos colas internas (urgentes y normales).

Decisión de diseño: se usan dos colas FIFO en lugar de una lista ordenada.
Con dos colas, encolar y desencolar son O(1) y se respeta el orden de llegada
dentro de cada prioridad. Una lista ordenada costaría O(n) por inserción.
"""
from typing import Generic, Iterator

from estructuras.cola import Cola
from estructuras.nodo import T


class ColaPrioridad(Generic[T]):
    """Los elementos urgentes salen antes que los normales (FIFO en cada grupo)."""

    def __init__(self) -> None:
        """Crea una cola de prioridad vacía."""
        self._urgentes: Cola[T] = Cola()
        self._normales: Cola[T] = Cola()

    def encolar(self, dato: T, urgente: bool = False) -> None:
        """Agrega un dato a la cola de su prioridad."""
        # O(1)
        if urgente:
            self._urgentes.encolar(dato)
        else:
            self._normales.encolar(dato)

    def desencolar(self) -> T:
        """Retorna el siguiente: primero urgentes, luego normales."""
        # O(1)
        if not self._urgentes.esta_vacia():
            return self._urgentes.desencolar()
        return self._normales.desencolar()

    def frente(self) -> T:
        """Retorna el siguiente a atender sin quitarlo."""
        # O(1)
        if not self._urgentes.esta_vacia():
            return self._urgentes.frente()
        return self._normales.frente()

    def eliminar(self, dato: T) -> bool:
        """Elimina un dato de la cola (p. ej. un pedido cancelado)."""
        # O(n)
        if self._urgentes.eliminar(dato):
            return True
        return self._normales.eliminar(dato)

    def esta_vacia(self) -> bool:
        """Indica si no hay elementos en espera."""
        # O(1)
        return self.__len__() == 0

    def __len__(self) -> int:
        """Total de elementos en espera."""
        # O(1)
        return len(self._urgentes) + len(self._normales)

    def __iter__(self) -> Iterator[T]:
        """Recorre en orden de atención (urgentes primero)."""
        # O(n) en total
        for dato in self._urgentes:
            yield dato
        for dato in self._normales:
            yield dato
