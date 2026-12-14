"""Pruebas unitarias de las operaciones básicas de la lista de tareas."""

import contextlib
import csv
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import app


class TodoOperationsTests(unittest.TestCase):
    def setUp(self):
        app._todos.clear()
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.output)
        self.redirect.__enter__()

    def tearDown(self):
        self.redirect.__exit__(None, None, None)
        app._todos.clear()

    def test_add_one_valid_task(self):
        self.assertTrue(app.add_one_task("Recibir mercancía"))
        self.assertEqual(app._todos, ["Recibir mercancía"])

    def test_add_multiple_tasks_preserves_order(self):
        app.add_one_task("Preparar pedido")
        app.add_one_task("Despachar pedido")
        self.assertEqual(app._todos, ["Preparar pedido", "Despachar pedido"])

    def test_rejects_empty_or_whitespace_title(self):
        for title in ("", "   ", "\t\n"):
            with self.subTest(title=repr(title)):
                self.assertFalse(app.add_one_task(title))
                self.assertEqual(app._todos, [])
        self.assertIn("título vacío", self.output.getvalue())

    def test_print_list_numbers_tasks_from_one(self):
        app._todos.extend(["Primera", "Segunda", "Tercera"])
        app.print_list()
        self.assertEqual(self.output.getvalue(), "1. Primera\n2. Segunda\n3. Tercera\n")

    def test_print_list_when_empty(self):
        app.print_list()
        self.assertIn("No hay tareas", self.output.getvalue())

    def test_delete_first_task(self):
        app._todos.extend(["Primera", "Segunda", "Tercera"])
        self.assertTrue(app.delete_task(1))
        self.assertEqual(app._todos, ["Segunda", "Tercera"])

    def test_delete_middle_task(self):
        app._todos.extend(["Primera", "Segunda", "Tercera"])
        self.assertTrue(app.delete_task(2))
        self.assertEqual(app._todos, ["Primera", "Tercera"])

    def test_delete_last_task(self):
        app._todos.extend(["Primera", "Segunda", "Tercera"])
        self.assertTrue(app.delete_task(3))
        self.assertEqual(app._todos, ["Primera", "Segunda"])

    def test_rejects_invalid_positions_without_changing_tasks(self):
        invalid_positions = (0, -1, 4, "abc", "", None, 1.5, True)
        original = ["Primera", "Segunda", "Tercera"]
        app._todos.extend(original)

        for position in invalid_positions:
            with self.subTest(position=repr(position)):
                self.assertFalse(app.delete_task(position))
                self.assertEqual(app._todos, original)

        self.assertIn("inválida", self.output.getvalue())
        self.assertIn("fuera de rango", self.output.getvalue())

    def test_invalid_delete_from_empty_list_does_not_change_it(self):
        self.assertFalse(app.delete_task(1))
        self.assertEqual(app._todos, [])
        self.assertIn("fuera de rango", self.output.getvalue())


class TodoPersistenceTests(unittest.TestCase):
    def setUp(self):
        app._todos.clear()
        self.previous_file = app.TODOS_FILE
        self.temp_dir = tempfile.TemporaryDirectory()
        app.TODOS_FILE = Path(self.temp_dir.name) / "todos.csv"
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.output)
        self.redirect.__enter__()

    def tearDown(self):
        self.redirect.__exit__(None, None, None)
        app._todos.clear()
        app.TODOS_FILE = self.previous_file
        self.temp_dir.cleanup()

    def read_csv_rows(self):
        with open(app.TODOS_FILE, "r", newline="", encoding="utf-8") as csv_file:
            return list(csv.reader(csv_file))

    def test_save_one_task(self):
        app._todos.append("Recibir mercancía")
        self.assertTrue(app.save_todos())
        self.assertEqual(self.read_csv_rows(), [["Recibir mercancía"]])

    def test_save_multiple_tasks_preserves_order(self):
        app._todos.extend(["Preparar pedido", "Despachar pedido"])
        self.assertTrue(app.save_todos())
        self.assertEqual(
            self.read_csv_rows(), [["Preparar pedido"], ["Despachar pedido"]]
        )

    def test_save_empty_list_creates_empty_csv(self):
        self.assertTrue(app.save_todos())
        self.assertTrue(app.TODOS_FILE.exists())
        self.assertEqual(app.TODOS_FILE.read_bytes(), b"")

    def test_save_overwrites_existing_csv_without_duplicates(self):
        app.TODOS_FILE.write_text('"Anterior"\n', encoding="utf-8")
        app._todos.extend(["Nuevo 1", "Nuevo 2"])
        self.assertTrue(app.save_todos())
        self.assertEqual(self.read_csv_rows(), [["Nuevo 1"], ["Nuevo 2"]])

    def test_load_saved_tasks(self):
        app._todos.extend(["Primera", "Segunda"])
        app.save_todos()
        app._todos.clear()
        self.assertTrue(app.load_todos())
        self.assertEqual(app._todos, ["Primera", "Segunda"])

    def test_load_replaces_current_tasks(self):
        app.TODOS_FILE.write_text('"Guardada"\n', encoding="utf-8")
        app._todos.extend(["Actual", "Otra actual"])
        self.assertTrue(app.load_todos())
        self.assertEqual(app._todos, ["Guardada"])

    def test_loading_twice_does_not_duplicate_tasks(self):
        app._todos.extend(["Primera", "Segunda"])
        app.save_todos()
        app._todos.clear()
        self.assertTrue(app.load_todos())
        self.assertTrue(app.load_todos())
        self.assertEqual(app._todos, ["Primera", "Segunda"])

    def test_missing_file_keeps_application_running_and_tasks(self):
        app._todos.append("Tarea en memoria")
        self.assertFalse(app.load_todos())
        self.assertEqual(app._todos, ["Tarea en memoria"])
        self.assertIn("No se encontró", self.output.getvalue())

    def test_special_characters_round_trip(self):
        titles = ["Muelles: recepción, zona 2", 'Revisar "cajas"', "Envío: mañana"]
        app._todos.extend(titles)
        self.assertTrue(app.save_todos())
        app._todos.clear()
        self.assertTrue(app.load_todos())
        self.assertEqual(app._todos, titles)
        self.assertEqual(self.read_csv_rows(), [[title] for title in titles])

    def test_full_add_save_clear_load_cycle(self):
        app.add_one_task("Carga de café, lote 4")
        app.add_one_task("Confirmar envío")
        self.assertTrue(app.save_todos())
        app._todos.clear()
        self.assertTrue(app.load_todos())
        self.assertEqual(app._todos, ["Carga de café, lote 4", "Confirmar envío"])


class TodoCliTests(unittest.TestCase):
    def setUp(self):
        app._todos.clear()
        self.previous_file = app.TODOS_FILE
        self.temp_dir = tempfile.TemporaryDirectory()
        app.TODOS_FILE = Path(self.temp_dir.name) / "todos.csv"
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.output)
        self.redirect.__enter__()

    def tearDown(self):
        self.redirect.__exit__(None, None, None)
        app._todos.clear()
        app.TODOS_FILE = self.previous_file
        self.temp_dir.cleanup()

    def run_cli(self, inputs):
        with patch("builtins.input", side_effect=inputs):
            app.main()
        return self.output.getvalue()

    def test_menu_displays_six_options(self):
        output = self.run_cli(["6"])
        for option, label in (
            ("1", "Agregar una nueva tarea"),
            ("2", "Mostrar tareas pendientes"),
            ("3", "Eliminar una tarea"),
            ("4", "Guardar tareas en CSV"),
            ("5", "Cargar tareas desde CSV"),
            ("6", "Salir"),
        ):
            self.assertIn(f"{option}. {label}", output)

    def test_add_task_from_cli(self):
        self.run_cli(["1", "Revisar inventario", "6"])
        self.assertEqual(app._todos, ["Revisar inventario"])
        self.assertIn("Tarea agregada correctamente", self.output.getvalue())

    def test_list_tasks_from_cli(self):
        app._todos.extend(["Revisar inventario", "Preparar despacho"])
        output = self.run_cli(["2", "6"])
        self.assertIn("1. Revisar inventario", output)
        self.assertIn("2. Preparar despacho", output)

    def test_delete_task_from_cli(self):
        app._todos.extend(["Revisar inventario", "Preparar despacho"])
        self.run_cli(["3", "1", "6"])
        self.assertEqual(app._todos, ["Preparar despacho"])
        self.assertIn('Tarea eliminada: "Revisar inventario"', self.output.getvalue())

    def test_rejects_invalid_menu_option_and_empty_input(self):
        output = self.run_cli(["9", "", "6"])
        self.assertGreaterEqual(output.count("Opción inválida"), 2)
        self.assertEqual(app._todos, [])

    def test_rejects_non_numeric_delete_position(self):
        app._todos.extend(["No borrar", "Tarea dos"])
        output = self.run_cli(["3", "abc", "6"])
        self.assertIn("Posición inválida", output)
        self.assertEqual(app._todos, ["No borrar", "Tarea dos"])

    def test_save_tasks_from_menu(self):
        app._todos.extend(["Primera", "Segunda"])
        self.run_cli(["4", "6"])
        with open(app.TODOS_FILE, "r", newline="", encoding="utf-8") as csv_file:
            self.assertEqual(
                list(csv.reader(csv_file)), [["Primera"], ["Segunda"]]
            )
        self.assertIn("guardadas correctamente", self.output.getvalue())

    def test_load_tasks_from_menu(self):
        app.TODOS_FILE.write_text('"Guardada"\n', encoding="utf-8")
        app._todos.append("Temporal")
        self.run_cli(["5", "6"])
        self.assertEqual(app._todos, ["Guardada"])
        self.assertIn("cargadas correctamente", self.output.getvalue())

    def test_runs_multiple_operations_consecutively(self):
        output = self.run_cli(
            ["1", "Revisar inventario", "1", "Preparar despacho", "2", "3", "1", "2", "6"]
        )
        self.assertEqual(app._todos, ["Preparar despacho"])
        self.assertIn("1. Revisar inventario", output)
        self.assertIn("2. Preparar despacho", output)
        self.assertIn("1. Preparar despacho", output)

    def test_exit_displays_goodbye(self):
        output = self.run_cli(["6"])
        self.assertIn("¡Hasta luego!", output)
        self.assertEqual(output.count("--- Lista de tareas ---"), 1)

    def test_eof_exits_without_traceback(self):
        with patch("builtins.input", side_effect=EOFError):
            app.main()
        output = self.output.getvalue()
        self.assertIn("Fin de la entrada", output)

    def test_keyboard_interrupt_exits_without_traceback(self):
        with patch("builtins.input", side_effect=KeyboardInterrupt):
            app.main()
        self.assertIn("Interrupción recibida", self.output.getvalue())


if __name__ == "__main__":
    unittest.main()
