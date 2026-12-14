"""Experimento: búsqueda en lista enlazada vs. tabla hash."""
import random
import time

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


class ResultadoBusqueda:
    """Resultados del experimento de búsqueda."""

    def __init__(self, n_clientes: int, n_busquedas: int,
                 tiempo_lista: float, tiempo_hash: float) -> None:
        """Guarda los tiempos medidos (segundos)."""
        self.n_clientes = n_clientes
        self.n_busquedas = n_busquedas
        self.tiempo_lista = tiempo_lista
        self.tiempo_hash = tiempo_hash


def experimento_busqueda(n_clientes: int = 10000, n_busquedas: int = 1000,
                         imprimir: bool = True) -> ResultadoBusqueda:
    """Carga n clientes aleatorios y mide n_busquedas en lista y en tabla hash."""
    random.seed(2026)
    lista: ListaEnlazada[Cliente] = ListaEnlazada()
    tabla: TablaHash[Cliente] = TablaHash()
    objetivos: ListaEnlazada[Cliente] = ListaEnlazada()
    paso = n_clientes // n_busquedas
    cargados = 0
    while cargados < n_clientes:
        codigo = random.randint(1, 1000000)
        if tabla.buscar(codigo) is not None:
            continue
        cliente = Cliente(codigo, "Cliente " + str(codigo), "3000000000", "Centro")
        lista.insertar_final(cliente)
        tabla.insertar(codigo, cliente)
        if cargados % paso == 0 and len(objetivos) < n_busquedas:
            objetivos.insertar_final(cliente)
        cargados += 1

    inicio = time.perf_counter()
    for objetivo in objetivos:
        lista.buscar(objetivo)
    tiempo_lista = time.perf_counter() - inicio

    inicio = time.perf_counter()
    for objetivo in objetivos:
        tabla.buscar(objetivo.codigo)
    tiempo_hash = time.perf_counter() - inicio

    resultado = ResultadoBusqueda(n_clientes, len(objetivos), tiempo_lista, tiempo_hash)
    if imprimir:
        _imprimir(resultado, tabla)
    return resultado


def _imprimir(r: ResultadoBusqueda, tabla: TablaHash) -> None:
    """Muestra la tabla de resultados."""
    print("\nExperimento: " + str(r.n_busquedas) + " búsquedas entre "
          + str(r.n_clientes) + " clientes")
    print("-" * 66)
    print("{:<22}{:>14}{:>26}".format("Estructura", "Total (s)", "Por búsqueda (microseg)"))
    print("-" * 66)
    print("{:<22}{:>14.6f}{:>26.2f}".format(
        "Lista enlazada", r.tiempo_lista, r.tiempo_lista / r.n_busquedas * 1000000))
    print("{:<22}{:>14.6f}{:>26.2f}".format(
        "Tabla hash", r.tiempo_hash, r.tiempo_hash / r.n_busquedas * 1000000))
    print("-" * 66)
    if r.tiempo_hash > 0:
        print("La tabla hash fue ~" + str(round(r.tiempo_lista / r.tiempo_hash)) + " veces más rápida.")
    print("Capacidad final de la tabla: " + str(tabla.capacidad())
          + " | factor de carga: " + str(round(tabla.factor_carga(), 3)))
