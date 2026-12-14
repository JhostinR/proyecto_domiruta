# DomiRuta Manizales

Sistema de gestión de domicilios en consola con estructuras de datos implementadas desde cero.
Estructuras de datos aplicadas (230G8F) — Universidad de Caldas — Docente: Julián David Buitrago Orozco.

**Integrantes:** _(escriba aquí los nombres de los integrantes del grupo)_

**Python:** 3.10 o superior (desarrollado y probado con 3.12). No requiere instalar paquetes.

## Ejecución

```
python main.py       # menú principal
python pruebas.py    # casos de prueba
```

## Estructura

```
domiruta/
├── estructuras/   nodo, lista_enlazada, pila, cola, cola_prioridad, tabla_hash, arbol_bst
├── modelo/        cliente, pedido (EstadoPedido), operacion
├── servicios/     gestor_pedidos, directorio_clientes
├── util/          recursion, experimentos
├── docs/          diagrama de clases
├── pruebas.py     casos de prueba
├── main.py        menú principal
└── ANALISIS.md    decisiones, experimento y complejidades
```

## Menú

1. Registrar cliente · 2. Buscar cliente por código (tabla hash) · 3. Crear pedido · 4. Asignar siguiente pedido
(cola de prioridad) · 5. Cancelar pedido · 6. Ver cola de espera · 7. Deshacer última operación (pila) ·
8. Marcar pedido como entregado · 9. Historial de un cliente con total recursivo · 10. Clientes ordenados (inorden) ·
11. Clientes en un rango de códigos · 12. Información y recorridos del árbol · 13. Experimento lista vs. hash ·
14. Ejecutar pruebas · 15. Cargar datos de demostración · 0. Salir

## Etiquetas de Git

`v1-listas` (Fase 1) · `v2-lineales` (Fase 2) · `v3-arboles` (Fase 3)

## Reglas técnicas

Sin `list`, `dict`, `set`, `tuple`, `collections`, `heapq`, `queue`, `bisect`, `sorted`, `min`/`max` sobre colecciones.
Única excepción: `[None] * capacidad` en el arreglo de la tabla hash.
