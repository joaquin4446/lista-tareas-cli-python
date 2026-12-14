"""Pruebas unitarias de las operaciones básicas de la lista de tareas."""

import contextlib
import io
import unittest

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


if __name__ == "__main__":
    unittest.main()
