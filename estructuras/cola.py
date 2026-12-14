"""Cola (FIFO) implementada con nodos enlazados."""
from typing import Generic, Iterator, Optional

from estructuras.nodo import Nodo, T


class Cola(Generic[T]):
    """Cola: el primero en entrar es el primero en salir."""

    def __init__(self) -> None:
        """Crea una cola vacía."""
        self._frente: Optional[Nodo[T]] = None
        self._final: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def encolar(self, dato: T) -> None:
        """Agrega un dato al final de la cola."""
        # O(1)
        nuevo = Nodo(dato)
        if self._final is None:
            self._frente = nuevo
        else:
            self._final.siguiente = nuevo
        self._final = nuevo
        self._tamano += 1

    def desencolar(self) -> T:
        """Quita y retorna el dato del frente; IndexError si está vacía."""
        # O(1)
        if self._frente is None:
            raise IndexError("No se puede desencolar: la cola está vacía")
        nodo = self._frente
        self._frente = nodo.siguiente
        if self._frente is None:
            self._final = None
        self._tamano -= 1
        return nodo.dato

    def frente(self) -> T:
        """Retorna el dato del frente sin quitarlo; IndexError si está vacía."""
        # O(1)
        if self._frente is None:
            raise IndexError("La cola está vacía")
        return self._frente.dato

    def eliminar(self, dato: T) -> bool:
        """Elimina la primera coincidencia (p. ej. un pedido cancelado)."""
        # O(n): recorre hasta encontrar el dato.
        previo: Optional[Nodo[T]] = None
        actual = self._frente
        while actual is not None:
            if actual.dato == dato:
                if previo is None:
                    self._frente = actual.siguiente
                else:
                    previo.siguiente = actual.siguiente
                if actual is self._final:
                    self._final = previo
                self._tamano -= 1
                return True
            previo = actual
            actual = actual.siguiente
        return False

    def esta_vacia(self) -> bool:
        """Indica si la cola no tiene elementos."""
        # O(1)
        return self._tamano == 0

    def __len__(self) -> int:
        """Cantidad de elementos en la cola."""
        # O(1)
        return self._tamano

    def __iter__(self) -> Iterator[T]:
        """Recorre del frente al final sin modificar la cola."""
        # O(n) en total
        actual = self._frente
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente
