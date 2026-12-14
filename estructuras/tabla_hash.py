"""Tabla hash con llave entera y encadenamiento."""
from typing import Generic, Optional, TypeVar

from estructuras.lista_enlazada import ListaEnlazada

V = TypeVar("V")


class _Entrada(Generic[V]):
    """Par clave-valor guardado en una cadena de la tabla."""

    def __init__(self, clave: int, valor: V) -> None:
        """Crea la entrada."""
        self._clave: int = clave
        self._valor: V = valor

    @property
    def clave(self) -> int:
        """Clave de la entrada."""
        return self._clave

    @property
    def valor(self) -> V:
        """Valor de la entrada."""
        return self._valor

    @valor.setter
    def valor(self, nuevo: V) -> None:
        """Actualiza el valor."""
        self._valor = nuevo


def _es_primo(numero: int) -> bool:
    """Indica si un número es primo."""
    if numero < 2:
        return False
    divisor = 2
    while divisor * divisor <= numero:
        if numero % divisor == 0:
            return False
        divisor += 1
    return True


def _siguiente_primo(minimo: int) -> int:
    """Retorna el primer primo mayor o igual a minimo."""
    candidato = minimo
    while not _es_primo(candidato):
        candidato += 1
    return candidato


class TablaHash(Generic[V]):
    """Tabla hash: hash = clave % capacidad, colisiones por encadenamiento."""

    CAPACIDAD_INICIAL = 11
    FACTOR_MAXIMO = 0.75

    def __init__(self) -> None:
        """Crea la tabla con capacidad inicial 11 (primo)."""
        self._capacidad: int = self.CAPACIDAD_INICIAL
        self._tabla = [None] * self._capacidad
        self._tamano: int = 0

    def insertar(self, clave: int, valor: V) -> None:
        """Inserta o actualiza una clave; redimensiona si la carga supera 0.75."""
        # O(1) promedio; O(n) cuando ocurre el redimensionamiento.
        self._colocar(clave, valor)
        if self.factor_carga() > self.FACTOR_MAXIMO:
            self._redimensionar()

    def buscar(self, clave: int) -> Optional[V]:
        """Retorna el valor de la clave o None si no existe."""
        # O(1) promedio; O(n) en el peor caso (todo en una cadena).
        cadena = self._tabla[clave % self._capacidad]
        if cadena is None:
            return None
        for entrada in cadena:
            if entrada.clave == clave:
                return entrada.valor
        return None

    def eliminar(self, clave: int) -> bool:
        """Elimina la clave; retorna False si no existía."""
        # O(1) promedio.
        cadena = self._tabla[clave % self._capacidad]
        if cadena is None:
            return False
        for entrada in cadena:
            if entrada.clave == clave:
                cadena.eliminar(entrada)
                self._tamano -= 1
                return True
        return False

    def factor_carga(self) -> float:
        """Elementos almacenados dividido entre la capacidad."""
        # O(1)
        return self._tamano / self._capacidad

    def capacidad(self) -> int:
        """Capacidad actual del arreglo."""
        # O(1)
        return self._capacidad

    def posicion_de(self, clave: int) -> int:
        """Posición del arreglo donde cae la clave."""
        # O(1)
        return clave % self._capacidad

    def __len__(self) -> int:
        """Cantidad de elementos almacenados."""
        # O(1)
        return self._tamano

    def _colocar(self, clave: int, valor: V) -> None:
        """Inserta sin revisar el factor de carga."""
        posicion = clave % self._capacidad
        if self._tabla[posicion] is None:
            self._tabla[posicion] = ListaEnlazada()
        cadena = self._tabla[posicion]
        for entrada in cadena:
            if entrada.clave == clave:
                entrada.valor = valor
                return
        cadena.insertar_final(_Entrada(clave, valor))
        self._tamano += 1

    def _redimensionar(self) -> None:
        """Duplica la capacidad al siguiente primo y reubica todo."""
        # O(n): se reinsertan todos los elementos.
        antigua = self._tabla
        capacidad_antigua = self._capacidad
        self._capacidad = _siguiente_primo(capacidad_antigua * 2)
        self._tabla = [None] * self._capacidad
        self._tamano = 0
        for posicion in range(capacidad_antigua):
            cadena = antigua[posicion]
            if cadena is not None:
                for entrada in cadena:
                    self._colocar(entrada.clave, entrada.valor)
