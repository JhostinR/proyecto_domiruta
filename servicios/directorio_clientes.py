"""Directorio de clientes: tabla hash para buscar y BST para reportes ordenados."""
from typing import Any, Callable, Optional

from estructuras.arbol_bst import ArbolBST
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


class DirectorioClientes:
    """Combina una tabla hash (búsqueda rápida) y un BST (orden por código)."""

    def __init__(self) -> None:
        """Crea un directorio vacío."""
        self._por_codigo: TablaHash[Cliente] = TablaHash()
        self._ordenado: ArbolBST[Cliente] = ArbolBST()

    def registrar(self, cliente: Cliente) -> bool:
        """Registra un cliente; retorna False si el código ya existe."""
        # O(1) promedio (hash) + O(h) (árbol)
        if self._por_codigo.buscar(cliente.codigo) is not None:
            return False
        self._por_codigo.insertar(cliente.codigo, cliente)
        self._ordenado.insertar(cliente)
        return True

    def buscar(self, codigo: int) -> Optional[Cliente]:
        """Busca un cliente por código con la tabla hash."""
        # O(1) promedio
        return self._por_codigo.buscar(codigo)

    def reporte_ordenado(self, visitar: Callable) -> None:
        """Visita los clientes en orden ascendente de código (inorden)."""
        # O(n)
        self._ordenado.inorden(visitar)

    def reporte_rango(self, desde: int, hasta: int, visitar: Callable) -> None:
        """Visita los clientes con código en [desde, hasta] podando ramas."""
        # O(h + k)
        limite_inferior = Cliente(desde, "", "", "")
        limite_superior = Cliente(hasta, "", "", "")
        self._ordenado.en_rango(limite_inferior, limite_superior, visitar)

    @property
    def arbol(self) -> ArbolBST[Cliente]:
        """Árbol de clientes (para mostrar altura, recorridos, etc.)."""
        return self._ordenado

    def __len__(self) -> int:
        """Cantidad de clientes registrados."""
        return len(self._por_codigo)
