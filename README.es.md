# Lista de tareas CLI en Python

Aplicación de terminal de 4Geeks Academy para gestionar tareas de un equipo de logística. Permite agregar, listar y eliminar tareas, además de guardarlas y recuperarlas desde CSV.

## Ejecutar la aplicación

```bash
python3 app.py
```

El menú ofrece seis opciones:

1. Agregar una nueva tarea.
2. Mostrar las tareas pendientes numeradas desde 1.
3. Eliminar una tarea por su número.
4. Guardar las tareas actuales.
5. Cargar y reemplazar las tareas actuales con las guardadas.
6. Salir sin guardar automáticamente.

Las funciones `save_todos()` y `load_todos()` gestionan `todos.csv`, ubicado junto a `app.py`. El archivo usa UTF-8 y una columna sin encabezado (una tarea por fila); guardar reemplaza su contenido. Se crea al guardar por primera vez. Si falta al cargar o hay un error de lectura, las tareas en memoria se conservan.

### Ejemplo de sesión

```text
Selecciona una opción (1-6): 1
Escribe el título de la tarea: Revisar inventario
Tarea agregada correctamente.
Selecciona una opción (1-6): 2
1. Revisar inventario
Selecciona una opción (1-6): 4
Tareas guardadas correctamente en todos.csv.
Selecciona una opción (1-6): 6
¡Hasta luego!
```

Las funciones disponibles son agregar, listar, eliminar, guardar y cargar tareas. La edición de tareas está fuera del alcance.

## Ejecutar las pruebas

Las pruebas automatizadas utilizan `unittest`, incluido en Python; no se requieren dependencias externas.

```bash
python3 test.py
```

El archivo `test.py` ejecuta las pruebas. El archivo `main.py` se conserva de la plantilla. La revisión final del proyecto queda pendiente.
