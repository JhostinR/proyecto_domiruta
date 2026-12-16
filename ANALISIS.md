# ANALISIS.md — DomiRuta Manizales (Estructuras de datos aplicadas, 230G8F)

## 1. Límite de recursión de Python (Fase 1)

Python limita la profundidad de recursión a unas **1 000 llamadas** (`sys.getrecursionlimit()` devuelve 1000).
Las funciones de `util/recursion.py` (`sumar_valores`, `contar_urgentes`, `buscar_recursivo`, `invertir_lista`)
hacen una llamada por nodo, por lo que una lista de más de ~1 000 nodos lanzaría `RecursionError`.
Para los historiales de pedidos de un cliente esto no es un problema práctico.

| Función | Caso base | Tipo de recursión |
|---|---|---|
| `sumar_valores` | nodo vacío → 0.0 | Lineal |
| `contar_urgentes` | nodo vacío → 0 | Lineal |
| `buscar_recursivo` | nodo vacío → False / encontrado → True | De cola |
| `invertir_lista` | lista vacía o último nodo | Lineal |

## 2. Decisiones de diseño

- **ColaPrioridad con dos colas internas** (urgentes y normales): `encolar` y `desencolar` son O(1) y se respeta
  el orden de llegada dentro de cada prioridad. Una lista ordenada costaría O(n) por cada inserción.
- **TablaHash**: arreglo `[None] * 11`, función `clave % capacidad`, colisiones por encadenamiento con la
  `ListaEnlazada` de la Fase 1 y redimensionamiento al siguiente primo (≥ 2 × capacidad) cuando el factor de carga supera 0.75
  (11 → 23 → 47 → …).
- **Deshacer con Pila**: cada operación (crear, cancelar, cambiar estado) se apila como `Operacion` con el pedido
  afectado y su estado anterior. Al deshacer una cancelación o una asignación el pedido vuelve a su estado anterior y,
  si era `EN_ESPERA`, se re-encola (queda al final de su grupo de prioridad). Al deshacer la creación, el pedido sale
  de la cola, del historial del cliente y de la tabla de pedidos.
- **DirectorioClientes**: la tabla hash resuelve la búsqueda por código y el BST mantiene a los clientes ordenados
  para los reportes (inorden y rango con poda de ramas).
- **ArbolBST**: no admite duplicados; `altura`, `contar_nodos` y `contar_hojas` son recursivos; el recorrido por
  niveles usa la `Cola` de la Fase 2.

## 3. Experimento: lista enlazada vs. tabla hash (Fase 2)

10 000 clientes con código aleatorio (semilla 2026) y 1 000 búsquedas medidas con `time.perf_counter()`.
(Opción 13 del menú. Los tiempos dependen del computador: vuelva a ejecutarlo y reemplace estos valores por los suyos.)

| Estructura | Tiempo total (s) | Tiempo por búsqueda (µs) |
|---|---:|---:|
| Lista enlazada | 1.561761 | 1561.76 |
| Tabla hash | 0.001865 | 1.87 |

La tabla hash resultó cientos de veces más rápida. En la lista cada búsqueda recorre en promedio n/2 nodos (O(n));
en la tabla, con factor de carga bajo (0.39 al final, capacidad 25717), las cadenas son muy cortas y la búsqueda
es O(1) en promedio. El costo es la memoria extra del arreglo y los redimensionamientos ocasionales, que se
amortizan porque la capacidad se duplica.

## 4. Complejidad de las operaciones principales

| Estructura | Operación | Complejidad |
|---|---|---|
| ListaEnlazada | insertar_inicio / insertar_final | O(1) |
| ListaEnlazada | insertar_en / eliminar / buscar / obtener | O(n) |
| Pila | apilar / desapilar / cima | O(1) |
| Cola | encolar / desencolar / frente | O(1) |
| Cola | eliminar (pedido cancelado) | O(n) |
| ColaPrioridad | encolar / desencolar | O(1) |
| TablaHash | insertar / buscar / eliminar | O(1) promedio, O(n) peor caso |
| TablaHash | redimensionar | O(n) |
| ArbolBST | insertar / buscar / eliminar | O(h): O(log n) balanceado, O(n) si está degenerado |
| ArbolBST | altura / contar_nodos / contar_hojas / recorridos | O(n) |
| ArbolBST | en_rango | O(h + k), k = elementos del rango |

## 5. Observación sobre el BST sin balanceo

Si los códigos se insertan ya ordenados (1, 2, 3, …), el BST se degenera en una lista: con 500 claves la altura
final es 500. Con 2 000 claves ordenadas la inserción recursiva supera el límite de recursión y lanza `RecursionError`.
