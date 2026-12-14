"""Árbol binario de búsqueda (BST) genérico."""
from typing import Any, Callable, Generic, Optional

from estructuras.cola import Cola
from estructuras.nodo import T


class NodoArbol(Generic[T]):
    """Nodo de un árbol binario: dato y dos hijos."""

    def __init__(self, dato: T) -> None:
        """Crea un nodo hoja."""
        self._dato: T = dato
        self._izquierdo: Optional["NodoArbol[T]"] = None
        self._derecho: Optional["NodoArbol[T]"] = None

    @property
    def dato(self) -> T:
        """Dato almacenado."""
        return self._dato

    @dato.setter
    def dato(self, valor: T) -> None:
        """Reemplaza el dato."""
        self._dato = valor

    @property
    def izquierdo(self) -> Optional["NodoArbol[T]"]:
        """Hijo izquierdo."""
        return self._izquierdo

    @izquierdo.setter
    def izquierdo(self, nodo: Optional["NodoArbol[T]"]) -> None:
        """Cambia el hijo izquierdo."""
        self._izquierdo = nodo

    @property
    def derecho(self) -> Optional["NodoArbol[T]"]:
        """Hijo derecho."""
        return self._derecho

    @derecho.setter
    def derecho(self, nodo: Optional["NodoArbol[T]"]) -> None:
        """Cambia el hijo derecho."""
        self._derecho = nodo


def _mayor(a: int, b: int) -> int:
    """Retorna el mayor de dos enteros (sin usar max)."""
    if a > b:
        return a
    return b


class ArbolBST(Generic[T]):
    """BST: los elementos deben ser comparables con '<'. No admite duplicados."""

    def __init__(self) -> None:
        """Crea un árbol vacío."""
        self._raiz: Optional[NodoArbol[T]] = None
        self._tamano: int = 0
        self._hecho: bool = False

    # ---------------------------------------------------------------- insertar
    def insertar(self, dato: T) -> bool:
        """Inserta un dato; retorna False si ya existía."""
        # O(h): h = altura (O(log n) balanceado, O(n) degenerado).
        self._hecho = False
        self._raiz = self._insertar_nodo(self._raiz, dato)
        return self._hecho

    def _insertar_nodo(self, nodo: Optional[NodoArbol[T]], dato: T) -> NodoArbol[T]:
        """Inserción recursiva; retorna la raíz del subárbol."""
        if nodo is None:  # caso base: se encontró el hueco
            self._hecho = True
            self._tamano += 1
            return NodoArbol(dato)
        if dato < nodo.dato:
            nodo.izquierdo = self._insertar_nodo(nodo.izquierdo, dato)
        elif nodo.dato < dato:
            nodo.derecho = self._insertar_nodo(nodo.derecho, dato)
        return nodo

    # ------------------------------------------------------------------ buscar
    def buscar(self, dato: T) -> Optional[T]:
        """Retorna el elemento almacenado igual a dato, o None."""
        # O(h)
        actual = self._raiz
        while actual is not None:
            if dato < actual.dato:
                actual = actual.izquierdo
            elif actual.dato < dato:
                actual = actual.derecho
            else:
                return actual.dato
        return None

    # ---------------------------------------------------------------- eliminar
    def eliminar(self, dato: T) -> bool:
        """Elimina un dato (hoja, un hijo o dos hijos); False si no existe."""
        # O(h)
        self._hecho = False
        self._raiz = self._eliminar_nodo(self._raiz, dato)
        if self._hecho:
            self._tamano -= 1
        return self._hecho

    def _eliminar_nodo(self, nodo: Optional[NodoArbol[T]], dato: T) -> Optional[NodoArbol[T]]:
        """Eliminación recursiva; retorna la nueva raíz del subárbol."""
        if nodo is None:  # caso base: el dato no existe
            return None
        if dato < nodo.dato:
            nodo.izquierdo = self._eliminar_nodo(nodo.izquierdo, dato)
        elif nodo.dato < dato:
            nodo.derecho = self._eliminar_nodo(nodo.derecho, dato)
        else:
            self._hecho = True
            if nodo.izquierdo is None:  # caso 1 (hoja) y caso 2 (solo hijo derecho)
                return nodo.derecho
            if nodo.derecho is None:  # caso 2 (solo hijo izquierdo)
                return nodo.izquierdo
            # caso 3: dos hijos -> se reemplaza por el sucesor inorden
            sucesor = nodo.derecho
            while sucesor.izquierdo is not None:
                sucesor = sucesor.izquierdo
            nodo.dato = sucesor.dato
            nodo.derecho = self._eliminar_nodo(nodo.derecho, sucesor.dato)
        return nodo

    # -------------------------------------------------------- mínimo y máximo
    def minimo(self) -> T:
        """Retorna el menor elemento; IndexError si el árbol está vacío."""
        # O(h)
        if self._raiz is None:
            raise IndexError("El árbol está vacío")
        actual = self._raiz
        while actual.izquierdo is not None:
            actual = actual.izquierdo
        return actual.dato

    def maximo(self) -> T:
        """Retorna el mayor elemento; IndexError si el árbol está vacío."""
        # O(h)
        if self._raiz is None:
            raise IndexError("El árbol está vacío")
        actual = self._raiz
        while actual.derecho is not None:
            actual = actual.derecho
        return actual.dato

    # ------------------------------------------- métricas (recursivas, O(n))
    def altura(self) -> int:
        """Altura en niveles (árbol vacío = 0, solo raíz = 1)."""
        # O(n): visita todos los nodos.
        return self._altura_nodo(self._raiz)

    def _altura_nodo(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Caso base: nodo vacío -> 0. Recursivo: 1 + mayor altura de los hijos."""
        if nodo is None:
            return 0
        return 1 + _mayor(self._altura_nodo(nodo.izquierdo), self._altura_nodo(nodo.derecho))

    def contar_nodos(self) -> int:
        """Cantidad de nodos, calculada recursivamente."""
        # O(n)
        return self._contar_nodos(self._raiz)

    def _contar_nodos(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Caso base: vacío -> 0. Recursivo: 1 + nodos de cada hijo."""
        if nodo is None:
            return 0
        return 1 + self._contar_nodos(nodo.izquierdo) + self._contar_nodos(nodo.derecho)

    def contar_hojas(self) -> int:
        """Cantidad de hojas, calculada recursivamente."""
        # O(n)
        return self._contar_hojas(self._raiz)

    def _contar_hojas(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Caso base: vacío -> 0; hoja -> 1. Recursivo: hojas de cada hijo."""
        if nodo is None:
            return 0
        if nodo.izquierdo is None and nodo.derecho is None:
            return 1
        return self._contar_hojas(nodo.izquierdo) + self._contar_hojas(nodo.derecho)

    # -------------------------------------------------------------- recorridos
    def preorden(self, visitar: Callable) -> None:
        """Raíz, izquierdo, derecho (recursivo)."""
        # O(n)
        self._preorden(self._raiz, visitar)

    def _preorden(self, nodo: Optional[NodoArbol[T]], visitar: Callable) -> None:
        """Preorden recursivo."""
        if nodo is None:
            return
        visitar(nodo.dato)
        self._preorden(nodo.izquierdo, visitar)
        self._preorden(nodo.derecho, visitar)

    def inorden(self, visitar: Callable) -> None:
        """Izquierdo, raíz, derecho (recursivo): produce el orden ascendente."""
        # O(n)
        self._inorden(self._raiz, visitar)

    def _inorden(self, nodo: Optional[NodoArbol[T]], visitar: Callable) -> None:
        """Inorden recursivo."""
        if nodo is None:
            return
        self._inorden(nodo.izquierdo, visitar)
        visitar(nodo.dato)
        self._inorden(nodo.derecho, visitar)

    def postorden(self, visitar: Callable) -> None:
        """Izquierdo, derecho, raíz (recursivo)."""
        # O(n)
        self._postorden(self._raiz, visitar)

    def _postorden(self, nodo: Optional[NodoArbol[T]], visitar: Callable) -> None:
        """Postorden recursivo."""
        if nodo is None:
            return
        self._postorden(nodo.izquierdo, visitar)
        self._postorden(nodo.derecho, visitar)
        visitar(nodo.dato)

    def por_niveles(self, visitar: Callable) -> None:
        """Recorrido en anchura usando la Cola de la Fase 2."""
        # O(n)
        if self._raiz is None:
            return
        cola: Cola[NodoArbol[T]] = Cola()
        cola.encolar(self._raiz)
        while not cola.esta_vacia():
            nodo = cola.desencolar()
            visitar(nodo.dato)
            if nodo.izquierdo is not None:
                cola.encolar(nodo.izquierdo)
            if nodo.derecho is not None:
                cola.encolar(nodo.derecho)

    # ------------------------------------------------------------ rango (poda)
    def en_rango(self, desde: T, hasta: T, visitar: Callable) -> None:
        """Visita en orden los elementos entre desde y hasta (ambos incluidos)."""
        # O(h + k): se podan las ramas fuera del rango; k = elementos visitados.
        self._en_rango(self._raiz, desde, hasta, visitar)

    def _en_rango(self, nodo: Optional[NodoArbol[T]], desde: T, hasta: T,
                  visitar: Callable) -> None:
        """Recursivo con poda: solo baja por donde puede haber valores del rango."""
        if nodo is None:
            return
        if desde < nodo.dato:  # hay candidatos a la izquierda
            self._en_rango(nodo.izquierdo, desde, hasta, visitar)
        if not (nodo.dato < desde) and not (hasta < nodo.dato):
            visitar(nodo.dato)
        if nodo.dato < hasta:  # hay candidatos a la derecha
            self._en_rango(nodo.derecho, desde, hasta, visitar)

    # ------------------------------------------------------------------- otros
    def esta_vacio(self) -> bool:
        """Indica si el árbol no tiene elementos."""
        # O(1)
        return self._raiz is None

    def __len__(self) -> int:
        """Cantidad de elementos almacenados."""
        # O(1)
        return self._tamano
