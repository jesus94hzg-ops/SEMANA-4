import unittest
from aportes import Aporte, Asociacion
from contextlib import redirect_stdout
from io import StringIO


class PruebasAportes(unittest.TestCase):
    def setUp(self):
        self.sistema = Asociacion()
        self.a = Aporte("0000000001", "Ana Perez", "Secretaria", 1, 25, "A")
        self.b = Aporte("0000000001", "Ana Perez", "Secretaria", 2, 30, "P")
        self.c = Aporte("0000000002", "Luis Ruiz", "Auxiliar", 1, 20, "A")

    def test_matriz(self):
        for a in [self.a, self.b, self.c]:
            self.sistema.registrar(a)
        integrantes, matriz = self.sistema.construir_matriz()
        self.assertEqual(len(integrantes), 2)
        self.assertEqual(matriz[0], [25.0, 0.0] + [None] * 10)
        self.assertEqual(matriz[1], [20.0] + [None] * 11)
        self.assertEqual(len(self.sistema.consultar("0000000001")), 2)

    def test_totales(self):
        for a in [self.a, self.b, self.c]:
            self.sistema.registrar(a)
        salida = StringIO()
        with redirect_stdout(salida):
            self.sistema.reporte()
        self.assertIn("45.00", salida.getvalue())
        self.assertIn("15.00", salida.getvalue())
        self.assertIn("USD 30.00", salida.getvalue())

    def test_validacion(self):
        for datos in [
            ("abc", "Ana", "Cargo", 1, 25, "A"),
            ("0000000001", "", "Cargo", 1, 25, "A"),
            ("0000000001", "Ana", "Cargo", 13, 25, "A"),
            ("0000000001", "Ana", "Cargo", 1, -25, "A"),
            ("0000000001", "Ana", "Cargo", 1, float("nan"), "A"),
            ("0000000001", "Ana", "Cargo", 1, 25, "Z"),
        ]:
            with self.assertRaises(ValueError):
                Aporte(*datos)

    def test_duplicado(self):
        self.sistema.registrar(self.a)
        with self.assertRaises(ValueError):
            self.sistema.registrar(self.a)

    def test_consulta_vacia(self):
        self.assertEqual(self.sistema.consultar("0000000001"), [])


if __name__ == "__main__":
    unittest.main()
