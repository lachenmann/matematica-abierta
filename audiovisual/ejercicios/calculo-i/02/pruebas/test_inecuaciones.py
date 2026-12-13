"""Cotejo matemático de los tres conjuntos solución, solo con la biblioteca estándar."""

import unittest
from decimal import Decimal, localcontext
from fractions import Fraction as F


def cociente(x):
    return (x**2 - x - 6) / (x**2 - 4)


def reciprocos(x):
    return abs((x - 1) / (x + 1)), abs((x + 1) / (x - 1))


def diferencia(x):
    """Miembro izquierdo menos miembro derecho de la tercera inecuación."""
    return (x + 1).sqrt() + (5 - x).sqrt() - abs(x - 2)


def cuadrado(a, b):
    """Coeficientes del cuadrado de a + b√2 en la base (1, √2)."""
    return a * a + 2 * b * b, 2 * a * b


class Inecuaciones(unittest.TestCase):
    def test_primera(self):
        for i in range(-360, 361):
            x = F(i, 60)
            pertenece = x < -2 or -2 < x <= 1 or x >= F(7, 3)
            cumple = x**2 != 4 and abs(cociente(x)) <= 2
            self.assertEqual(cumple, pertenece, x)

    def test_hueco_y_extremos(self):
        for x in (F(-2), F(2)):
            with self.assertRaises(ZeroDivisionError):
                cociente(x)
        self.assertEqual(F(-2 - 3, -2 - 2), F(5, 4))
        self.assertEqual(cociente(F(1)), 2)
        self.assertEqual(cociente(F(7, 3)), -2)

    def test_segunda(self):
        for i in range(-360, 361):
            x = F(i, 60)
            pertenece = x <= -3 or -F(1, 3) <= x <= F(1, 3) or x >= 3
            cumple = abs(x) != 1 and sum(reciprocos(x)) <= F(5, 2)
            self.assertEqual(cumple, pertenece, x)
            if abs(x) != 1:
                a, b = reciprocos(x)
                self.assertEqual(reciprocos(-x), (b, a))
                self.assertEqual(a * b, 1)

    def test_extremos_y_polos_de_la_segunda(self):
        for x in (F(-1), F(1)):
            with self.assertRaises(ZeroDivisionError):
                reciprocos(x)
        for x in (F(1, 3), F(3)):
            self.assertEqual(reciprocos(x), (F(1, 2), 2))
            self.assertEqual(reciprocos(-x), (2, F(1, 2)))

    def test_tercera(self):
        with localcontext() as ctx:
            ctx.prec = 60
            radio = 2 * Decimal(2).sqrt()
            for i in range(-200, 601):
                x = Decimal(i) / 100
                pertenece = -1 <= x <= 2 - radio or 2 + radio <= x <= 5
                cumple = -1 <= x <= 5 and diferencia(x) <= 0
                self.assertEqual(cumple, pertenece, x)
            # Comprobar a ambos lados de cada extremo irracional.
            for signo in (-1, 1):
                extremo = 2 + signo * radio
                paso = signo * Decimal("1e-35")
                self.assertLess(diferencia(extremo + paso), 0)
                self.assertGreater(diferencia(extremo - paso), 0)

    def test_extremos_exactos(self):
        for x in (Decimal(-1), Decimal(5)):
            self.assertEqual(diferencia(x), Decimal(6).sqrt() - 3)
            self.assertLess(diferencia(x), 0)
        # x = 2 + signo·2√2. Ambas raíces son positivas, pues √2 > 1.
        for signo in (-1, 1):
            x = (2, signo * 2)
            raiz_a, raiz_b = (signo, 1), (-signo, 1)
            self.assertEqual(cuadrado(*raiz_a), (x[0] + 1, x[1]))
            self.assertEqual(cuadrado(*raiz_b), (5 - x[0], -x[1]))
            suma = tuple(a + b for a, b in zip(raiz_a, raiz_b))
            self.assertEqual(suma, (0, abs(x[1])))

    def test_solucion_espuria(self):
        u = Decimal(0)
        self.assertTrue(4 * (9 - u**2) <= (u**2 - 6) ** 2)
        self.assertLess(u**2 - 6, 0)
        self.assertGreater(diferencia(u + 2), 0)


if __name__ == "__main__":
    unittest.main()
