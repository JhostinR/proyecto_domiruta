"""Pila (LIFO) implementada con nodos enlazados."""
from typing import Generic, Optional

from estructuras.nodo import Nodo, T


class Pila(Generic[T]):
    """Pila: el último en entrar es el primero en salir."""

    def __init__(self) -> None:
        """Crea una pila vacía."""
        self._cima: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def apilar(self, dato: T) -> None:
        """Coloca un dato en la cima."""
        # O(1)
        nuevo = Nodo(dato)
        nuevo.siguiente = self._cima
        self._cima = nuevo
        self._tamano += 1

    def desapilar(self) -> T:
        """Quita y retorna el dato de la cima; IndexError si está vacía."""
        # O(1)
        if self._cima is None:
            raise IndexError("No se puede desapilar: la pila está vacía")
        nodo = self._cima
        self._cima = nodo.siguiente
        self._tamano -= 1
        return nodo.dato

    def cima(self) -> T:
        """Retorna el dato de la cima sin quitarlo; IndexError si está vacía."""
        # O(1)
        if self._cima is None:
            raise IndexError("La pila está vacía")
        return self._cima.dato

    def esta_vacia(self) -> bool:
        """Indica si la pila no tiene elementos."""
        # O(1)
        return self._tamano == 0

    def __len__(self) -> int:
        """Cantidad de elementos apilados."""
        # O(1)
        return self._tamano
