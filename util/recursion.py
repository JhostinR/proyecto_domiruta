"""Funciones recursivas (sin ciclos) sobre listas enlazadas.

Límite de recursión de Python: ~1000 llamadas (sys.getrecursionlimit()).
Una lista de más de ~1000 nodos provocaría RecursionError en estas funciones.
"""
from typing import Any, Optional

from estructuras.nodo import Nodo


def sumar_valores(nodo: Optional[Nodo]) -> float:
    """Suma el valor de todos los pedidos de un historial."""
    # Caso base: nodo vacío -> 0.0
    if nodo is None:
        return 0.0
    # Caso recursivo: valor actual + suma del resto. Recursión lineal (no de cola).
    return nodo.dato.valor + sumar_valores(nodo.siguiente)


def contar_urgentes(nodo: Optional[Nodo]) -> int:
    """Cuenta los pedidos urgentes de un historial."""
    # Caso base: nodo vacío -> 0
    if nodo is None:
        return 0
    # Caso recursivo: cuenta el resto y suma 1 si el actual es urgente. Lineal.
    resto = contar_urgentes(nodo.siguiente)
    if nodo.dato.urgente:
        return resto + 1
    return resto


def buscar_recursivo(nodo: Optional[Nodo], dato: Any) -> bool:
    """Indica si un dato está en la lista."""
    # Caso base 1: llegó al final sin encontrarlo -> False
    if nodo is None:
        return False
    # Caso base 2: lo encontró -> True
    if nodo.dato == dato:
        return True
    # Caso recursivo: buscar en el resto. Recursión de cola (la llamada es lo último).
    return buscar_recursivo(nodo.siguiente, dato)


def invertir_lista(nodo: Optional[Nodo]) -> Optional[Nodo]:
    """Invierte físicamente la lista simple y retorna la nueva cabeza."""
    # Caso base: lista vacía o último nodo -> ese nodo es la nueva cabeza
    if nodo is None or nodo.siguiente is None:
        return nodo
    # Caso recursivo: invertir el resto y enlazar el siguiente de vuelta al actual.
    # Recursión lineal: el trabajo se hace al regresar de la llamada.
    nueva_cabeza = invertir_lista(nodo.siguiente)
    nodo.siguiente.siguiente = nodo
    nodo.siguiente = None
    return nueva_cabeza
