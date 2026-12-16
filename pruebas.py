from typing import Callable

from estructuras.arbol_bst import ArbolBST
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente
from modelo.pedido import EstadoPedido
from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos
from util.recursion import (buscar_recursivo, contar_urgentes, invertir_lista,
                            sumar_valores)


class _Resumen:
    """Contador de pruebas que pasan y fallan."""

    def __init__(self) -> None:
        self.pasadas = 0
        self.falladas = 0


def _correr(numero: str, descripcion: str, prueba: Callable, resumen: _Resumen) -> None:
    """Ejecuta una prueba e imprime si pasa o falla."""
    try:
        prueba()
        print("  [PASA]  " + numero + ". " + descripcion)
        resumen.pasadas += 1
    except Exception as error:
        print("  [FALLA] " + numero + ". " + descripcion + "  ->  " + repr(error))
        resumen.falladas += 1


def _directorio() -> DirectorioClientes:
    """Crea un directorio con un cliente (código 1) para las pruebas."""
    directorio = DirectorioClientes()
    directorio.registrar(Cliente(1, "Ana", "3001112233", "Centro"))
    return directorio


def _sistema() -> GestorPedidos:
    """Crea un gestor de pedidos con el directorio de pruebas."""
    return GestorPedidos(_directorio())


def caso_1() -> None:
    """Eliminar de una lista vacía retorna False sin lanzar error."""
    assert ListaEnlazada().eliminar(5) is False


def caso_2() -> None:
    """Invertir recursivamente 1->2->3->4 da 4->3->2->1."""
    lista: ListaEnlazada[int] = ListaEnlazada()
    for numero in range(1, 5):
        lista.insertar_final(numero)
    lista.reemplazar_cabeza(invertir_lista(lista.obtener_cabeza()))
    assert str(lista) == "4 -> 3 -> 2 -> 1"
    assert len(lista) == 4


def caso_3() -> None:
    """Crear pedido, cancelarlo y deshacer: vuelve a EN_ESPERA."""
    gestor = _sistema()
    pedido = gestor.crear_pedido(1, "Pizza", 30000.0, "Centro", False)
    gestor.cancelar_pedido(pedido.id)
    assert pedido.estado == EstadoPedido.CANCELADO
    gestor.deshacer()
    assert pedido.estado == EstadoPedido.EN_ESPERA
    assert gestor.cantidad_en_espera() == 1


def caso_4() -> None:
    """Encolar normal A, urgente B, normal C, urgente D -> sale B, D, A, C."""
    cola: ColaPrioridad[str] = ColaPrioridad()
    cola.encolar("A", False)
    cola.encolar("B", True)
    cola.encolar("C", False)
    cola.encolar("D", True)
    salida = ""
    while not cola.esta_vacia():
        salida += cola.desencolar()
    assert salida == "BDAC"


def caso_5() -> None:
    """Códigos 3, 14 y 25 (capacidad 11) quedan en la posición 3 y se encuentran."""
    tabla: TablaHash[str] = TablaHash()
    tabla.insertar(3, "a")
    tabla.insertar(14, "b")
    tabla.insertar(25, "c")
    assert tabla.capacidad() == 11
    assert tabla.posicion_de(3) == 3
    assert tabla.posicion_de(14) == 3
    assert tabla.posicion_de(25) == 3
    assert tabla.buscar(3) == "a" and tabla.buscar(14) == "b" and tabla.buscar(25) == "c"
    assert tabla.buscar(99) is None


def caso_6() -> None:
    """12 elementos en capacidad 11: se redimensiona y conserva los datos."""
    tabla: TablaHash[int] = TablaHash()
    for clave in range(1, 13):
        tabla.insertar(clave, clave * 10)
    assert tabla.capacidad() == 23
    assert len(tabla) == 12
    for clave in range(1, 13):
        assert tabla.buscar(clave) == clave * 10


def _arbol_ejemplo() -> ArbolBST:
    """Árbol con 50, 30, 70, 20, 40, 60, 80 (altura 3)."""
    arbol: ArbolBST[int] = ArbolBST()
    arbol.insertar(50)
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)
    return arbol


def caso_7() -> None:
    """BST: insertar 50, 30, 70, 20, 40, 60, 80 y recorrer en inorden."""
    arbol = _arbol_ejemplo()
    salida = ListaEnlazada()
    arbol.inorden(salida.insertar_final)
    assert str(salida) == "20 -> 30 -> 40 -> 50 -> 60 -> 70 -> 80"


def caso_8() -> None:
    """BST: eliminar la raíz 50 (dos hijos) y recorrer en inorden."""
    arbol = _arbol_ejemplo()
    assert arbol.eliminar(50) is True
    salida = ListaEnlazada()
    arbol.inorden(salida.insertar_final)
    assert str(salida) == "20 -> 30 -> 40 -> 60 -> 70 -> 80"


def extra_a() -> None:
    """BST: eliminar hoja, un hijo y dos hijos mantiene el orden."""
    arbol = _arbol_ejemplo()
    assert arbol.eliminar(20) and arbol.eliminar(30) and arbol.eliminar(50)
    assert arbol.eliminar(99) is False
    salida = ListaEnlazada()
    arbol.inorden(salida.insertar_final)
    assert str(salida) == "40 -> 60 -> 70 -> 80"


def extra_b() -> None:
    """BST: altura, nodos, hojas, mínimo, máximo y consulta por rango."""
    arbol = _arbol_ejemplo()
    assert arbol.altura() == 3 and arbol.contar_nodos() == 7 and arbol.contar_hojas() == 4
    assert arbol.minimo() == 20 and arbol.maximo() == 80
    rango = ListaEnlazada()
    arbol.en_rango(35, 65, rango.insertar_final)
    assert str(rango) == "40 -> 50 -> 60"
    niveles = ListaEnlazada()
    arbol.por_niveles(niveles.insertar_final)
    assert str(niveles) == "50 -> 30 -> 70 -> 20 -> 40 -> 60 -> 80"


def extra_c() -> None:
    """Deshacer la creación de un pedido lo saca de la cola y del historial."""
    gestor = _sistema()
    gestor.crear_pedido(1, "Arepas", 8000.0, "Chipre", True)
    gestor.deshacer()
    assert gestor.cantidad_en_espera() == 0
    assert gestor.deshacer() is None


def extra_d() -> None:
    """Funciones recursivas: sumar, contar urgentes y buscar."""
    directorio = _directorio()
    gestor = GestorPedidos(directorio)
    gestor.crear_pedido(1, "A", 100.0, "Centro", True)
    pedido_b = gestor.crear_pedido(1, "B", 200.0, "Centro", False)
    gestor.crear_pedido(1, "C", 300.0, "Centro", True)
    cabeza = directorio.buscar(1).historial.obtener_cabeza()
    assert sumar_valores(cabeza) == 600.0
    assert contar_urgentes(cabeza) == 2
    assert buscar_recursivo(cabeza, pedido_b)


def ejecutar_todas() -> bool:
    """Ejecuta todas las pruebas; retorna True si todas pasan."""
    resumen = _Resumen()
    print("\n=== Casos de prueba mínimos ===")
    _correr("1", "Eliminar de una lista vacía retorna False", caso_1, resumen)
    _correr("2", "Invertir recursivamente 1->2->3->4", caso_2, resumen)
    _correr("3", "Crear pedido, cancelarlo y deshacer -> EN_ESPERA", caso_3, resumen)
    _correr("4", "Cola de prioridad: B, D, A, C", caso_4, resumen)
    _correr("5", "Tabla hash: 3, 14 y 25 en la posición 3", caso_5, resumen)
    _correr("6", "Tabla hash: 12 elementos redimensionan", caso_6, resumen)
    _correr("7", "BST: inserción y recorrido inorden ordenado", caso_7, resumen)
    _correr("8", "BST: eliminar la raíz (dos hijos) e inorden", caso_8, resumen)
    print("=== Pruebas adicionales ===")
    _correr("A", "BST: eliminar (hoja, un hijo, dos hijos)", extra_a, resumen)
    _correr("B", "BST: altura, hojas, rango y niveles", extra_b, resumen)
    _correr("C", "Deshacer la creación de un pedido", extra_c, resumen)
    _correr("D", "Funciones recursivas sobre el historial", extra_d, resumen)
    print("\nResultado: " + str(resumen.pasadas) + " pasan, " + str(resumen.falladas) + " fallan.")
    return resumen.falladas == 0


if __name__ == "__main__":
    ejecutar_todas()