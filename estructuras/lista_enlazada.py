"""Lista enlazada simple construida con nodos."""
from typing import Generic, Iterator, Optional

from estructuras.nodo import Nodo, T


class ListaEnlazada(Generic[T]):
    """Lista enlazada simple con referencia a la cabeza y a la cola."""

    def __init__(self) -> None:
        """Crea una lista vacía."""
        self._cabeza: Optional[Nodo[T]] = None
        self._cola: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def insertar_inicio(self, dato: T) -> None:
        """Agrega un dato al inicio de la lista."""
        # O(1): solo se reajusta la cabeza.
        nuevo = Nodo(dato)
        nuevo.siguiente = self._cabeza
        self._cabeza = nuevo
        if self._cola is None:
            self._cola = nuevo
        self._tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Agrega un dato al final de la lista."""
        # O(1): se usa la referencia al último nodo.
        nuevo = Nodo(dato)
        if self._cola is None:
            self._cabeza = nuevo
        else:
            self._cola.siguiente = nuevo
        self._cola = nuevo
        self._tamano += 1

    def insertar_en(self, pos: int, dato: T) -> None:
        """Inserta un dato en la posición indicada (0 hasta len)."""
        # O(n): hay que recorrer hasta la posición anterior.
        if pos < 0 or pos > self._tamano:
            raise IndexError("Posición inválida: " + str(pos))
        if pos == 0:
            self.insertar_inicio(dato)
            return
        if pos == self._tamano:
            self.insertar_final(dato)
            return
        anterior = self._nodo_en(pos - 1)
        nuevo = Nodo(dato)
        nuevo.siguiente = anterior.siguiente
        anterior.siguiente = nuevo
        self._tamano += 1

    def eliminar(self, dato: T) -> bool:
        """Elimina la primera coincidencia; retorna False si no existe."""
        # O(n): recorre hasta encontrar el dato.
        previo: Optional[Nodo[T]] = None
        actual = self._cabeza
        while actual is not None:
            if actual.dato == dato:
                if previo is None:
                    self._cabeza = actual.siguiente
                else:
                    previo.siguiente = actual.siguiente
                if actual is self._cola:
                    self._cola = previo
                self._tamano -= 1
                return True
            previo = actual
            actual = actual.siguiente
        return False

    def buscar(self, dato: T) -> int:
        """Retorna la posición del dato o -1 si no está."""
        # O(n): búsqueda lineal.
        posicion = 0
        actual = self._cabeza
        while actual is not None:
            if actual.dato == dato:
                return posicion
            posicion += 1
            actual = actual.siguiente
        return -1

    def obtener(self, pos: int) -> T:
        """Retorna el dato de la posición; lanza IndexError si no es válida."""
        # O(n): recorre hasta la posición.
        if pos < 0 or pos >= self._tamano:
            raise IndexError("Posición inválida: " + str(pos))
        return self._nodo_en(pos).dato

    def obtener_cabeza(self) -> Optional[Nodo[T]]:
        """Retorna el primer nodo (para las funciones recursivas)."""
        # O(1)
        return self._cabeza

    def reemplazar_cabeza(self, nueva_cabeza: Optional[Nodo[T]]) -> None:
        """Usa una nueva cabeza (p. ej. tras invertir) y recalcula cola y tamaño."""
        # O(n): se recorre para recalcular el último nodo y el tamaño.
        self._cabeza = nueva_cabeza
        self._cola = None
        self._tamano = 0
        actual = nueva_cabeza
        while actual is not None:
            self._cola = actual
            self._tamano += 1
            actual = actual.siguiente

    def esta_vacia(self) -> bool:
        """Indica si la lista no tiene elementos."""
        # O(1)
        return self._tamano == 0

    def __len__(self) -> int:
        """Cantidad de elementos."""
        # O(1)
        return self._tamano

    def __iter__(self) -> Iterator[T]:
        """Recorre los datos de cabeza a cola."""
        # O(n) en total
        actual = self._cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente

    def __str__(self) -> str:
        """Representación 'a -> b -> c'."""
        # O(n)
        if self._cabeza is None:
            return "(lista vacía)"
        texto = ""
        primero = True
        for dato in self:
            if not primero:
                texto += " -> "
            texto += str(dato)
            primero = False
        return texto

    def _nodo_en(self, pos: int) -> Nodo[T]:
        """Retorna el nodo de la posición (ya validada)."""
        actual = self._cabeza
        for _ in range(pos):
            actual = actual.siguiente
        return actual
