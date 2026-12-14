# Lista de tareas CLI en Python

Proyecto académico de 4Geeks Academy para gestionar tareas de un equipo de logística desde la terminal. La aplicación se está desarrollando por etapas.

## Funciones implementadas hasta ahora

- Agregar títulos de tareas válidos a una lista en memoria.
- Mostrar tareas en orden de inserción, numeradas desde 1.
- Eliminar una tarea por su posición y rechazar entradas inválidas.
- `save_todos()` guarda las tareas actuales.
- `load_todos()` carga las tareas guardadas y reemplaza la lista activa.

La persistencia utiliza `todos.csv`, junto a `app.py`. Cada título se guarda en una fila de una sola columna usando CSV y UTF-8; guardar sobrescribe el contenido anterior. `load_todos()` conserva la lista actual si no encuentra el archivo o si ocurre un error al leerlo.

## Ejecutar las pruebas

Se utiliza `unittest`, incluido en Python; no se requieren dependencias externas.

```bash
python3 test.py
```

Las operaciones están en `app.py`. El archivo `main.py` se conserva de la plantilla. El menú CLI y la revisión final del proyecto todavía están pendientes.
