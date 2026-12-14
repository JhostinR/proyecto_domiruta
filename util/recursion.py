from typing import Any, Optional

from estructuras.nodo import Nodo


def sumar_valores(nodo: Optional[Nodo]) -> float:
    """Suma el valor de todos los pedidos de un historial."""
    if nodo is None:
        return 0.0
    return nodo.dato.valor + sumar_valores(nodo.siguiente)


def contar_urgentes(nodo: Optional[Nodo]) -> int:
    """Cuenta los pedidos urgentes de un historial."""
    if nodo is None:
        return 0
    resto = contar_urgentes(nodo.siguiente)
    if nodo.dato.urgente:
        return resto + 1
    return resto


def buscar_recursivo(nodo: Optional[Nodo], dato: Any) -> bool:
    """Indica si un dato está en la lista."""
    if nodo is None:
        return False
    if nodo.dato == dato:
        return True
    return buscar_recursivo(nodo.siguiente, dato)


def invertir_lista(nodo: Optional[Nodo]) -> Optional[Nodo]:
    """Invierte físicamente la lista simple y retorna la nueva cabeza."""
    if nodo is None or nodo.siguiente is None:
        return nodo
    nueva_cabeza = invertir_lista(nodo.siguiente)
    nodo.siguiente.siguiente = nodo
    nodo.siguiente = None
    return nueva_cabeza
