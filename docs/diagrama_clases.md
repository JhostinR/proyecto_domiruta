# Diagrama de clases

Pegue este código en https://mermaid.live para exportarlo como imagen (PNG/SVG), o dibújelo a mano y súbalo como foto a esta carpeta.

```mermaid
classDiagram
    class Nodo~T~ { -_dato  -_siguiente }
    class ListaEnlazada~T~ { -_cabeza  -_cola  -_tamano  +insertar_inicio()  +insertar_final()  +insertar_en()  +eliminar()  +buscar()  +obtener() }
    class Pila~T~ { -_cima  -_tamano  +apilar()  +desapilar()  +cima() }
    class Cola~T~ { -_frente  -_final  -_tamano  +encolar()  +desencolar()  +frente()  +eliminar() }
    class ColaPrioridad~T~ { -_urgentes  -_normales  +encolar()  +desencolar()  +eliminar() }
    class TablaHash~V~ { -_tabla  -_capacidad  -_tamano  +insertar()  +buscar()  +eliminar()  +factor_carga() }
    class NodoArbol~T~ { -_dato  -_izquierdo  -_derecho }
    class ArbolBST~T~ { -_raiz  +insertar()  +buscar()  +eliminar()  +minimo()  +maximo()  +altura()  +en_rango() }
    class Cliente { -_codigo  -_nombre  -_telefono  -_barrio  -_historial }
    class Pedido { -_id  -_codigo_cliente  -_descripcion  -_valor  -_barrio_destino  -_urgente  -_estado }
    class EstadoPedido { <<enumeration>> EN_ESPERA  ASIGNADO  ENTREGADO  CANCELADO }
    class Operacion { -_tipo  -_dato_afectado  -_estado_anterior }
    class DirectorioClientes { +registrar()  +buscar()  +reporte_ordenado()  +reporte_rango() }
    class GestorPedidos { +crear_pedido()  +asignar_siguiente()  +cancelar_pedido()  +deshacer() }

    Nodo <-- ListaEnlazada
    Nodo <-- Pila
    Nodo <-- Cola
    Cola <-- ColaPrioridad
    ListaEnlazada <-- TablaHash : encadenamiento
    NodoArbol <-- ArbolBST
    Cola <.. ArbolBST : recorrido por niveles
    ListaEnlazada <-- Cliente : historial
    Cliente "1" o-- "*" Pedido
    Pedido --> EstadoPedido
    Operacion --> Pedido
    DirectorioClientes --> TablaHash
    DirectorioClientes --> ArbolBST
    GestorPedidos --> ColaPrioridad
    GestorPedidos --> Pila
    GestorPedidos --> TablaHash
    GestorPedidos --> DirectorioClientes
```
