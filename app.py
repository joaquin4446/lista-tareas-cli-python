"""Operaciones básicas para gestionar una lista de tareas en memoria."""

_todos = []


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


if __name__ == "__main__":
    print("Operaciones básicas disponibles; el menú CLI se implementará en una etapa posterior.")
    print_list()
