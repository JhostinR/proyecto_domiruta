"""DomiRuta Manizales - menú principal (ejecutar con: python main.py)."""
import sys

from modelo.cliente import Cliente
from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos
from util import experimentos
from util.recursion import contar_urgentes, sumar_valores
import pruebas


def leer_texto(mensaje: str) -> str:
    """Pide un texto no vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor != "":
            return valor
        print("  El valor no puede estar vacío.")


def leer_entero(mensaje: str) -> int:
    """Pide un número entero."""
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("  Ingrese un número entero válido.")


def leer_decimal(mensaje: str) -> float:
    """Pide un número decimal."""
    while True:
        try:
            return float(input(mensaje).strip())
        except ValueError:
            print("  Ingrese un número válido.")


def leer_si_no(mensaje: str) -> bool:
    """Pide una respuesta s/n."""
    while True:
        respuesta = input(mensaje + " (s/n): ").strip().lower()
        if respuesta == "s" or respuesta == "si":
            return True
        if respuesta == "n" or respuesta == "no":
            return False
        print("  Responda s o n.")


class Aplicacion:
    """Aplicación de consola de DomiRuta."""

    def __init__(self) -> None:
        """Crea el directorio de clientes y el gestor de pedidos."""
        self._directorio = DirectorioClientes()
        self._gestor = GestorPedidos(self._directorio)

    # ------------------------------------------------------------------ menú
    def ejecutar(self) -> None:
        """Muestra el menú hasta que el usuario elija salir."""
        while True:
            self._mostrar_menu()
            opcion = input("Seleccione una opción: ").strip()
            print()
            try:
                if opcion == "1":
                    self.registrar_cliente()
                elif opcion == "2":
                    self.buscar_cliente()
                elif opcion == "3":
                    self.crear_pedido()
                elif opcion == "4":
                    self.asignar_siguiente()
                elif opcion == "5":
                    self.cancelar_pedido()
                elif opcion == "6":
                    self.ver_cola()
                elif opcion == "7":
                    self.deshacer()
                elif opcion == "8":
                    self.entregar_pedido()
                elif opcion == "9":
                    self.ver_historial()
                elif opcion == "10":
                    self.reporte_ordenado()
                elif opcion == "11":
                    self.reporte_rango()
                elif opcion == "12":
                    self.info_arbol()
                elif opcion == "13":
                    experimentos.experimento_busqueda()
                elif opcion == "14":
                    pruebas.ejecutar_todas()
                elif opcion == "15":
                    self.cargar_demo()
                elif opcion == "0":
                    print("¡Hasta pronto!")
                    return
                else:
                    print("Opción no válida.")
            except ValueError as error:
                print("Error: " + str(error))
            except RecursionError:
                print("Error: se superó el límite de recursión de Python ("
                      + str(sys.getrecursionlimit()) + " llamadas).")
            input("\nPresione Enter para continuar...")

    @staticmethod
    def _mostrar_menu() -> None:
        """Imprime las opciones del menú."""
        print("\n" + "=" * 52)
        print("        DOMIRUTA MANIZALES - GESTIÓN DE DOMICILIOS")
        print("=" * 52)
        print(" 1. Registrar cliente")
        print(" 2. Buscar cliente por código")
        print(" 3. Crear pedido")
        print(" 4. Asignar siguiente pedido")
        print(" 5. Cancelar pedido")
        print(" 6. Ver cola de espera")
        print(" 7. Deshacer última operación")
        print(" 8. Marcar pedido como entregado")
        print(" 9. Ver historial de un cliente (con total recursivo)")
        print("10. Reporte: clientes ordenados (inorden)")
        print("11. Reporte: clientes en un rango de códigos")
        print("12. Información del árbol y recorridos")
        print("13. Experimento: lista enlazada vs. tabla hash")
        print("14. Ejecutar pruebas")
        print("15. Cargar datos de demostración")
        print(" 0. Salir")

    # -------------------------------------------------------------- opciones
    def registrar_cliente(self) -> None:
        """Registra un cliente nuevo."""
        codigo = leer_entero("Código del cliente: ")
        nombre = leer_texto("Nombre: ")
        telefono = leer_texto("Teléfono: ")
        barrio = leer_texto("Barrio: ")
        if self._directorio.registrar(Cliente(codigo, nombre, telefono, barrio)):
            print("Cliente registrado.")
        else:
            print("Ya existe un cliente con el código " + str(codigo) + ".")

    def buscar_cliente(self) -> None:
        """Busca un cliente por código (tabla hash)."""
        cliente = self._directorio.buscar(leer_entero("Código a buscar: "))
        print(cliente if cliente is not None else "No se encontró el cliente.")

    def crear_pedido(self) -> None:
        """Crea un pedido para un cliente."""
        codigo = leer_entero("Código del cliente: ")
        descripcion = leer_texto("Descripción: ")
        valor = leer_decimal("Valor: ")
        barrio = leer_texto("Barrio de destino: ")
        urgente = leer_si_no("¿Es urgente?")
        pedido = self._gestor.crear_pedido(codigo, descripcion, valor, barrio, urgente)
        print("Pedido creado: " + str(pedido))

    def asignar_siguiente(self) -> None:
        """Asigna el siguiente pedido de la cola de prioridad."""
        pedido = self._gestor.asignar_siguiente()
        if pedido is None:
            print("No hay pedidos en espera.")
        else:
            print("Pedido asignado: " + str(pedido))

    def cancelar_pedido(self) -> None:
        """Cancela un pedido por id."""
        pedido = self._gestor.cancelar_pedido(leer_entero("Id del pedido: "))
        print("Pedido cancelado: " + str(pedido))

    def entregar_pedido(self) -> None:
        """Marca un pedido asignado como entregado."""
        pedido = self._gestor.entregar_pedido(leer_entero("Id del pedido: "))
        print("Pedido entregado: " + str(pedido))

    def ver_cola(self) -> None:
        """Muestra la cola de espera en orden de atención."""
        print("COLA DE ESPERA (urgentes primero):")
        posicion = 1
        for pedido in self._gestor.cola_de_espera():
            print("  " + str(posicion) + ". " + str(pedido))
            posicion += 1
        if posicion == 1:
            print("  (vacía)")

    def deshacer(self) -> None:
        """Deshace la última operación."""
        operacion = self._gestor.deshacer()
        if operacion is None:
            print("No hay operaciones para deshacer.")
        else:
            print("Operación deshecha: " + str(operacion))
            print("Estado actual: " + str(operacion.dato_afectado))

    def ver_historial(self) -> None:
        """Muestra el historial de un cliente y sus totales recursivos."""
        cliente = self._directorio.buscar(leer_entero("Código del cliente: "))
        if cliente is None:
            print("No se encontró el cliente.")
            return
        print("Historial de " + cliente.nombre + ":")
        if cliente.historial.esta_vacia():
            print("  (sin pedidos)")
        for pedido in cliente.historial:
            print("  " + str(pedido))
        cabeza = cliente.historial.obtener_cabeza()
        print("Total (recursivo): $" + str(sumar_valores(cabeza)))
        print("Pedidos urgentes (recursivo): " + str(contar_urgentes(cabeza)))

    def reporte_ordenado(self) -> None:
        """Lista los clientes ordenados por código."""
        print("CLIENTES ORDENADOS POR CÓDIGO (inorden):")
        if len(self._directorio) == 0:
            print("  (no hay clientes)")
        self._directorio.reporte_ordenado(lambda cliente: print("  " + str(cliente)))

    def reporte_rango(self) -> None:
        """Lista los clientes con código dentro de un rango."""
        desde = leer_entero("Código inicial: ")
        hasta = leer_entero("Código final: ")
        print("CLIENTES CON CÓDIGO EN [" + str(desde) + ", " + str(hasta) + "]:")
        self._directorio.reporte_rango(desde, hasta, lambda cliente: print("  " + str(cliente)))

    def info_arbol(self) -> None:
        """Muestra métricas y recorridos del árbol de clientes."""
        arbol = self._directorio.arbol
        if arbol.esta_vacio():
            print("El árbol está vacío.")
            return
        print("Nodos: " + str(arbol.contar_nodos()) + " | Hojas: " + str(arbol.contar_hojas())
              + " | Altura: " + str(arbol.altura()))
        print("Menor código: " + str(arbol.minimo().codigo)
              + " | Mayor código: " + str(arbol.maximo().codigo))
        print("Preorden:   ", end="")
        arbol.preorden(lambda c: print(c.codigo, end=" "))
        print("\nInorden:    ", end="")
        arbol.inorden(lambda c: print(c.codigo, end=" "))
        print("\nPostorden:  ", end="")
        arbol.postorden(lambda c: print(c.codigo, end=" "))
        print("\nPor niveles:", end=" ")
        arbol.por_niveles(lambda c: print(c.codigo, end=" "))
        print()

    def cargar_demo(self) -> None:
        """Carga clientes y pedidos de ejemplo para la demostración."""
        self._directorio.registrar(Cliente(50, "Laura Gómez", "3001234567", "Centro"))
        self._directorio.registrar(Cliente(30, "Carlos Ríos", "3109876543", "Chipre"))
        self._directorio.registrar(Cliente(70, "María Torres", "3205551122", "Palermo"))
        self._directorio.registrar(Cliente(20, "Andrés Pérez", "3151112233", "Fátima"))
        self._directorio.registrar(Cliente(40, "Sofía Ramírez", "3012223344", "Estrella"))
        self._directorio.registrar(Cliente(60, "Juan Castro", "3123334455", "Milán"))
        self._directorio.registrar(Cliente(80, "Valentina Ruiz", "3184445566", "La Enea"))
        self._gestor.crear_pedido(50, "Hamburguesa doble", 25000.0, "Centro", False)
        self._gestor.crear_pedido(30, "Pizza familiar", 42000.0, "Chipre", False)
        self._gestor.crear_pedido(70, "Medicamentos", 18000.0, "Palermo", True)
        self._gestor.crear_pedido(50, "Bandeja paisa", 28000.0, "Centro", True)
        print("Datos de demostración cargados: 7 clientes y 4 pedidos.")


if __name__ == "__main__":
    Aplicacion().ejecutar()
