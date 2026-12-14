"""Nodo enlazado genérico: base de las estructuras dinámicas."""
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class Nodo(Generic[T]):
    """Nodo simple: guarda un dato y la referencia al siguiente nodo."""

    def __init__(self, dato: T) -> None:
        """Crea un nodo sin enlazar."""
        self._dato: T = dato
        self._siguiente: Optional["Nodo[T]"] = None

    @property
    def dato(self) -> T:
        """Dato almacenado en el nodo."""
        # O(1)
        return self._dato

    @dato.setter
    def dato(self, valor: T) -> None:
        """Reemplaza el dato almacenado."""
        # O(1)
        self._dato = valor

    @property
    def siguiente(self) -> Optional["Nodo[T]"]:
        """Nodo que sigue (None si es el último)."""
        # O(1)
        return self._siguiente

    @siguiente.setter
    def siguiente(self, nodo: Optional["Nodo[T]"]) -> None:
        """Cambia el nodo siguiente."""
        # O(1)
        self._siguiente = nodo
