"""Operaciones básicas para gestionar una lista de tareas en memoria."""

import csv
from pathlib import Path

_todos = []
TODOS_FILE = Path(__file__).with_name("todos.csv")


def add_one_task(title):
    """Agrega un título no vacío a la lista activa.

    Devuelve True si se agregó la tarea y False si el título no es válido.
    """
    if not isinstance(title, str) or not title.strip():
        print("No se puede agregar una tarea con un título vacío.")
        return False

    _todos.append(title.strip())
    print("Tarea agregada correctamente.")
    return True


def print_list():
    """Imprime las tareas en orden, numeradas desde 1."""
    if not _todos:
        print("No hay tareas en la lista.")
        return

    for number, title in enumerate(_todos, start=1):
        print(f"{number}. {title}")


def delete_task(number_to_delete):
    """Elimina la tarea indicada por su posición (numeración desde 1).

    Devuelve True si se eliminó la tarea y False si la posición no es válida.
    """
    if isinstance(number_to_delete, bool) or not isinstance(number_to_delete, (int, str)):
        print("Posición inválida. Introduce un número de tarea válido.")
        return False

    try:
        number = int(number_to_delete)
    except (TypeError, ValueError, OverflowError):
        print("Posición inválida. Introduce un número de tarea válido.")
        return False

    if number < 1 or number > len(_todos):
        print("Posición fuera de rango. No se eliminó ninguna tarea.")
        return False

    deleted_title = _todos.pop(number - 1)
    print(f'Tarea eliminada: "{deleted_title}".')
    return True


def save_todos():
    """Guarda cada tarea como una fila de una sola columna en todos.csv."""
    try:
        with open(TODOS_FILE, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            for title in _todos:
                writer.writerow([title])
    except (OSError, csv.Error, UnicodeError) as error:
        print(f"Error al guardar las tareas: {error}")
        return False

    print("Tareas guardadas correctamente en todos.csv.")
    return True


def load_todos():
    """Carga las tareas desde todos.csv, reemplazando la lista activa."""
    loaded_todos = []
    try:
        with open(TODOS_FILE, "r", newline="", encoding="utf-8") as csv_file:
            reader = csv.reader(csv_file)
            for row in reader:
                if len(row) != 1:
                    raise csv.Error("cada fila debe contener un solo título")
                loaded_todos.append(row[0])
    except FileNotFoundError:
        print("No se encontró todos.csv; las tareas actuales se mantienen.")
        return False
    except (OSError, csv.Error, UnicodeError) as error:
        print(f"Error al cargar las tareas: {error}. Las tareas actuales se mantienen.")
        return False

    _todos[:] = loaded_todos
    print("Tareas cargadas correctamente desde todos.csv.")
    return True


def main():
    """Ejecuta el menú interactivo para gestionar las tareas."""
    while True:
        print("\n--- Lista de tareas ---")
        print("1. Agregar una nueva tarea")
        print("2. Mostrar tareas pendientes")
        print("3. Eliminar una tarea")
        print("4. Guardar tareas en CSV")
        print("5. Cargar tareas desde CSV")
        print("6. Salir")

        try:
            option = input("Selecciona una opción (1-6): ").strip()

            if option == "1":
                title = input("Escribe el título de la tarea: ")
                add_one_task(title)
            elif option == "2":
                print_list()
            elif option == "3":
                number = input("Introduce el número de la tarea que deseas eliminar: ")
                try:
                    number_to_delete = int(number.strip())
                except (ValueError, AttributeError):
                    print("Posición inválida. Introduce un número entero.")
                else:
                    delete_task(number_to_delete)
            elif option == "4":
                save_todos()
            elif option == "5":
                load_todos()
            elif option == "6":
                print("¡Hasta luego!")
                break
            else:
                print("Opción inválida. Selecciona un número del 1 al 6.")
        except EOFError:
            print("\nFin de la entrada. Saliendo del programa.")
            break
        except KeyboardInterrupt:
            print("\nInterrupción recibida. Saliendo del programa.")
            break


if __name__ == "__main__":
    main()
