# Guía para estudiar el código (cada integrante debe poder explicarlo)

1. **Nodo / ListaEnlazada**: cada nodo guarda un dato y apunta al siguiente. `insertar_final` es O(1) porque la lista guarda `_cola`.
   Al eliminar el último nodo hay que actualizar `_cola`.
2. **Recursión** (`util/recursion.py`): identifique en cada función el caso base y el caso recursivo. `buscar_recursivo` es de cola;
   las demás son lineales. `invertir_lista` enlaza el siguiente de vuelta al actual al regresar de la llamada.
3. **Pila** (deshacer): LIFO. Cada operación se apila como `Operacion` (tipo, pedido, estado anterior). Deshacer = desapilar y restaurar.
4. **Cola y ColaPrioridad**: dos colas (urgentes y normales). Primero se atiende la de urgentes; dentro de cada una, orden de llegada.
   Pregunta típica: *cambiar el criterio de prioridad* → se modifica `encolar`/`desencolar` en `cola_prioridad.py`.
5. **TablaHash**: `clave % capacidad`; colisiones en una `ListaEnlazada` por posición; si el factor de carga > 0.75, la capacidad pasa
   al siguiente primo ≥ 2 × capacidad y se reubican todos los elementos (`_redimensionar`).
   Ejemplo: 3, 14 y 25 con capacidad 11 caen en la posición 3.
6. **ArbolBST**: izquierda menores, derecha mayores. Eliminación: hoja, un hijo, dos hijos (se reemplaza por el sucesor inorden).
   Recorridos: preorden (raíz-izq-der), inorden (izq-raíz-der → ordenado), postorden (izq-der-raíz), por niveles (con Cola).
   `en_rango` poda ramas: solo baja a la izquierda si `desde < nodo` y a la derecha si `nodo < hasta`.
   Pregunta típica: *imprimir el recorrido postorden* → menú opción 12 o `arbol.postorden(...)`.
7. **Flujo de la demostración**: registrar cliente → crear pedido urgente → asignar siguiente → deshacer → reporte ordenado de clientes.
   (Opción 15 del menú carga datos de ejemplo.)
