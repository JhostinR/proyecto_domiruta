"""Modelo de cliente."""
from estructuras.lista_enlazada import ListaEnlazada
from modelo.pedido import Pedido


class Cliente:
    """Cliente de DomiRuta; el código es la llave de la tabla hash y del árbol."""

    def __init__(self, codigo: int, nombre: str, telefono: str, barrio: str) -> None:
        """Crea un cliente con historial de pedidos vacío."""
        self._codigo: int = codigo
        self._nombre: str = nombre
        self._telefono: str = telefono
        self._barrio: str = barrio
        self._historial: ListaEnlazada[Pedido] = ListaEnlazada()

    @property
    def codigo(self) -> int:
        """Código único del cliente."""
        return self._codigo

    @property
    def nombre(self) -> str:
        """Nombre del cliente."""
        return self._nombre

    @property
    def telefono(self) -> str:
        """Teléfono del cliente."""
        return self._telefono

    @property
    def barrio(self) -> str:
        """Barrio del cliente."""
        return self._barrio

    @property
    def historial(self) -> ListaEnlazada[Pedido]:
        """Historial de pedidos (del más antiguo al más reciente)."""
        return self._historial

    def agregar_pedido(self, pedido: Pedido) -> None:
        """Agrega un pedido al final del historial."""
        self._historial.insertar_final(pedido)

    def __lt__(self, otro: "Cliente") -> bool:
        """Compara por código (necesario para el árbol)."""
        return self._codigo < otro._codigo

    def __eq__(self, otro: object) -> bool:
        """Dos clientes son iguales si tienen el mismo código."""
        if not isinstance(otro, Cliente):
            return NotImplemented
        return self._codigo == otro._codigo

    def __str__(self) -> str:
        """Texto legible del cliente."""
        return ("[" + str(self._codigo) + "] " + self._nombre + " | tel " + self._telefono
                + " | barrio " + self._barrio)
